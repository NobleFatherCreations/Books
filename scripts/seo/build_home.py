#!/usr/bin/env python3
"""Homepage v23 (owner direction 2026-12-17/18: Apple-style minimal, bespoke "gentleman" motion). Replaces the v18 builder.

Sources (edit these, never the output; homepage rule 9):
  design/hub-v23/template.html   markup with {{SLOTS}}
  design/hub-v23/home.css        styles
  design/hub-v23/home.js         behaviour (no library; nothing stored; no outside requests)
  design/hub-v23/data.json       the 14 books' copy and facts, groups, look-ups, tools, Portals, NFC, footer
  design/hub-v23/img/            every picture the page shows (already sized WebP/PNG)
  design/hub-v23/favicon.html    inline icon
  tools/fonts/newsreader, tools/fonts/public-sans font masters, subset here
  hub/sources.html               the Sources figures (works, named ideas) are read from it
Output:
  hub/catalogue-redesign.html    (build_site.py then writes the SEO head into it)
  hub/media/v23/*                absolute /media/v23/... paths (rule 8)
  hub/f/nf23-*.woff2             subset fonts

Full chain (sites.json hub.buildCommand):
  build_home.py && build_site.py && visit-counter.py hub/catalogue-redesign.html hub/topics.html hub/about.html hub/sources.html
"""
import html, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "design/hub-v23"
HUB = ROOT / "hub"
MEDIA = HUB / "media/v23"
FONTS = HUB / "f"
E = lambda s: html.escape(str(s), quote=True)
TITLES = {"faith": "The Sacred Divide", "children": "Playground Protectors", "feminine": "The Sovereign Divine Feminine",
          "fractal": "The Fractal", "fracture": "The Fracture", "wook": "The Festie Codex", "festival": "The Festie Bible",
          "longafter": "The Long After", "silence": "The Silence", "repair": "The Repair", "atwill": "At Will",
          "slowtake": "The Slow Take", "loop": "The Loop", "scale": "The Weighing"}
FRACTURE_NAMES = re.compile(r"\b(Trump|Musk|Bezos|Gates|Zuckerberg|Buffett|Dimon|Fink|Thiel|Soros|Koch|Murdoch|Obama|Biden|Clinton|Epstein)\b")


def media(name):
    """Copy one source picture into /media/v23 and return (url, width, height)."""
    src = SRC / "img" / name
    MEDIA.mkdir(parents=True, exist_ok=True)
    out = MEDIA / name
    if not out.exists() or out.read_bytes() != src.read_bytes():
        shutil.copyfile(src, out)
    w, h = Image.open(src).size
    return f"/media/v23/{name}", w, h


def fonts(text):
    """Newsreader (Production Type; opsz 6-72 so text and display sizes each get their own cut; wght kept for the
    'ink settles' headings) + Public Sans for small interface labels, subset to the page. Chosen 2026-12-18 against
    Literata, EB Garamond, Crimson Pro, Source Serif 4 and Fraunces, set in the page's own copy (owner order 11)."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    FONTS.mkdir(exist_ok=True)
    chars = "".join(sorted(set(text + " .,;:!?'\"“”‘’—–-()&/0123456789$@%+…→")))
    jobs = [("tools/fonts/newsreader/Newsreader[opsz,wght].ttf", "nf23-newsreader.woff2", {"wght": (250, 600), "opsz": (6, 72)}),
            ("tools/fonts/newsreader/Newsreader-Italic[opsz,wght].ttf", "nf23-newsreader-italic.woff2", {"wght": (300, 500), "opsz": (6, 72)}),
            ("tools/fonts/public-sans/PublicSans[wght].ttf", "nf23-public-sans.woff2", {"wght": (400, 700)})]
    with tempfile.TemporaryDirectory() as tmp:
        for src, out, axes in jobs:
            f = TTFont(ROOT / src)
            f = instancer.instantiateVariableFont(f, axes)
            mid = Path(tmp) / (out + ".ttf")
            f.save(mid)
            subprocess.run([sys.executable, "-m", "fontTools.subset", str(mid), f"--text={chars}", "--flavor=woff2",
                            f"--output-file={FONTS / out}", "--layout-features=kern,liga,calt,lnum,onum,pnum,tnum"], check=True)
    # fallback faces with matched metrics, so the swap from Georgia/Arial moves nothing (zero layout shift)
    return ("@font-face{font-family:'Newsreader';src:url(/f/nf23-newsreader.woff2) format('woff2');font-weight:250 600;font-style:normal;font-display:swap}"
            "@font-face{font-family:'Newsreader';src:url(/f/nf23-newsreader-italic.woff2) format('woff2');font-weight:300 500;font-style:italic;font-display:swap}"
            "@font-face{font-family:'Public Sans';src:url(/f/nf23-public-sans.woff2) format('woff2');font-weight:400 700;font-style:normal;font-display:swap}"
            "@font-face{font-family:'Newsreader fb';src:local('Georgia');size-adjust:92%;ascent-override:80%;descent-override:29%;line-gap-override:0%}"
            "@font-face{font-family:'Public Sans fb';src:local('Arial'),local('Helvetica');size-adjust:101%;ascent-override:95%;descent-override:22%;line-gap-override:0%}")


def sources_figures():
    s = (HUB / "sources.html").read_text(encoding="utf-8")
    m = re.search(r"<b>([\d,]+)</b> works cited and <b>([\d,]+)</b> named ideas", s)
    assert m, "hub/sources.html: works/named ideas figures not found"
    return m.group(1), m.group(2)


def main():
    d = json.loads((SRC / "data.json").read_text())
    books = d["books"]
    # the owner's final book copy (written separately, 2026-12-18) wins over the placeholders in data.json
    final = ROOT / "docs/hub-redesign/BOOK-COPY.json"
    if final.exists():
        fc = json.loads(final.read_text())
        fc = fc.get("books", fc) if isinstance(fc, dict) else fc
        fc = {x["slug"]: x for x in fc} if isinstance(fc, list) else fc
        for b in books:
            for k in ("statement", "forWhom", "inside", "quote", "shelfLine", "readHref"):
                if k in fc.get(b["slug"], {}):
                    b[k] = fc[b["slug"]][k]
        print(f"book copy: {sum(1 for b in books if b['slug'] in fc)} of 14 books from {final.relative_to(ROOT)}")
    else:
        print("book copy: docs/hub-redesign/BOOK-COPY.json not found; data.json placeholders used")
    assert len(books) == 14, f"{len(books)} books in data.json, expected 14"
    for b in books:   # rule 7: titles exactly as the books have them
        assert TITLES[b["slug"]] == b["title"], f"title mismatch for {b['slug']}: {b['title']!r}"
    fr = next(b for b in books if b["slug"] == "fracture")
    assert not FRACTURE_NAMES.search(" ".join([fr["shelfLine"], fr["statement"], fr["forWhom"], fr["quote"], *fr["inside"]])), "rule 6: a living person is named in The Fracture's copy"
    for b in books:
        assert len(b["shelfLine"].split()) <= 10, f"{b['slug']}: shelfLine over 10 words (owner order 11: one hero line)"

    hero, hw, hh = media("brand-figure-900.webp")
    groups = {g["id"]: g for g in d["groups"]}
    count = {g: sum(1 for b in books if b["group"] == g) for g in groups}
    rows = "\n".join(f'        <li><button type="button" data-g="{E(g["id"])}" aria-pressed="false"><span class="q">{E(g["q"])}</span>'
                     f'<span class="n" aria-label="{count[g["id"]]} books">{count[g["id"]]}</span><span class="why">{E(g["why"])}</span></button></li>'
                     for g in d["groups"])
    cards, client = [], []
    for i, b in enumerate(books):
        url, w, h = media(f'{b["slug"]}-480.webp')
        lg = media(f'{b["slug"]}-760.webp')[0] if (SRC / "img" / f'{b["slug"]}-760.webp').exists() else url
        cards.append(f'      <li class="book" data-slug="{b["slug"]}" data-group="{b["group"]}" style="--crop:{b["crop"]}"><a class="bk" href="{E(b["readHref"])}">'
                     f'<span class="seat"><span class="cov"><img src="{url}" alt="" width="{w}" height="{h}" loading="{"eager" if i < 3 else "lazy"}" decoding="async"><i class="sheen"></i></span></span>'
                     f'<h3>{E(b["title"])}</h3><p>{E(b["shelfLine"])}</p></a></li>')
        client.append({k: b[k] for k in ("slug", "group", "title", "statement", "forWhom", "inside", "quote", "shelfLine", "readHref", "crop")} | {"img": url, "lg": lg})
    look = "\n".join(f'      <li><a href="{E(x["href"])}">{E(x["label"])}</a></li>' for x in d["lookups"])
    tools = []
    for t in d["tools"]:
        url, w, h = media(t["img"])
        tools.append(f'      <a class="card tool" href="{t["href"]}"><span class="tc"><img src="{url}" alt="" loading="lazy" decoding="async" width="{w}" height="{h}"></span>'
                     f'<span><h3>{E(t["title"])}</h3><p>{E(t["text"])}</p></span></a>')
    names = d["portals"]["names"]
    por = []
    for i, n in enumerate(names):
        day, w, h = media(f"portal-{i}-day-720.webp")
        night, _, _ = media(f"portal-{i}-night-720.webp")
        por.append(f'        <li class="slide" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(names)}: {E(n)}" data-name="{E(n)}"><figure class="fig">'
                   f'<img src="{day}" alt="{E(n)}, a resin pendant in daylight" width="{w}" height="{h}" loading="lazy" decoding="async" draggable="false">'
                   f'<img class="night" src="{night}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async" draggable="false">'
                   f'<figcaption class="fig-cap"><h3>{E(n)}</h3></figcaption></figure></li>')
    dots = "".join(f'<button type="button" aria-label="{E(n)}" aria-current="{"true" if i == 0 else "false"}"><i></i></button>' for i, n in enumerate(names))
    nfc, nw, nh = media(d["nfc"]["img"])
    sig, sw, sh = media("signature.png")
    works, ideas = sources_figures()
    h1 = "".join(f'<span class="ln"><span>{E(x)}</span></span>' + (" " if k < len(d["hero"]["h1"]) - 1 else "") for k, x in enumerate(d["hero"]["h1"]))
    idx = "".join(f'<a href="{E(x["href"])}">{E(x["label"])}</a>' for x in d["hero"]["index"])
    ext = lambda u: ' target="_blank" rel="noopener"' if u.startswith("http") else ""
    support = "".join(f'<a href="{E(x["href"])}"{ext(x["href"])}>{E(x["label"])}</a>' for x in d["support"])
    social = "".join(f'<a href="{E(x["href"])}" target="_blank" rel="noopener me">{E(x["label"])}</a>' for x in d["social"])

    # pictures the CSS uses (the crest's mask): copy them, and fail if the CSS names one that does not exist
    css_src = (SRC / "home.css").read_text()
    for name in sorted(set(re.findall(r"url\(/media/v23/([\w.-]+)\)", css_src))):
        assert (SRC / "img" / name).exists(), f"home.css uses /media/v23/{name} but design/hub-v23/img/{name} is missing"
        media(name)
    slots = {"FAVICON": (SRC / "favicon.html").read_text().strip(), "HERO_IMG": hero, "HERO_W": hw, "HERO_H": hh, "FONT_DISPLAY": "nf23-newsreader.woff2",
             "H1": h1, "LEDE": E(d["hero"]["lede"]), "CTA": E(d["hero"]["cta"]["label"]), "CTA_HREF": d["hero"]["cta"]["href"], "INDEX": idx,
             "ROWS": rows, "BOOKS": "\n".join(cards), "LOOKUPS": look, "TOOLS": "\n".join(tools),
             "SRC_WORKS": works, "SRC_WORKS_N": works.replace(",", ""), "SRC_IDEAS": ideas,
             "P_BRAND": E(d["portals"]["brand"]), "P_COPY": E(d["portals"]["copy"]), "PORTALS": "\n".join(por), "DOTS": dots, "P_N": len(names), "P_FIRST": E(names[0]),
             "NFC_TITLE": E(d["nfc"]["title"]), "NFC_TEXT": E(d["nfc"]["text"]), "NFC_IMG": nfc, "NFC_W": nw, "NFC_H": nh, "NFC_ALT": E(d["nfc"]["alt"]),
             "SIG_IMG": sig, "SIG_W": sw, "SIG_H": sh, "SUPPORT": support, "SOCIAL": social,
             "DATA": json.dumps({"books": client}, ensure_ascii=False).replace("</", "<\\/"),
             "JS": (SRC / "home.js").read_text()}
    page = (SRC / "template.html").read_text()
    # the font subset must cover every character the page can show, the sheet's copy included
    shown = page + json.dumps(d, ensure_ascii=False) + works + ideas + "0123456789,"
    slots["FONTFACE"] = fonts(html.unescape(re.sub(r"<[^>]+>", " ", shown)))
    slots["CSS"] = (SRC / "home.css").read_text()
    for k, v in slots.items():
        page = page.replace("{{" + k + "}}", str(v))
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    assert not left, f"unfilled slots: {left}"
    # rule 8 and rule 2: no relative asset paths, no outside requests from the page itself
    assert not re.search(r'(?:src|href)="(?:media|fonts|f)/', page), "relative asset path"
    assert not re.search(r'url\((?![\'"]?(?:data:|/|#|%23))', page), "relative url() in CSS (rule 8: absolute paths only)"
    assert not re.search(r'<(?:script|link|img|iframe)[^>]+(?:src|href)="https?://', page), "outside request in the page"
    assert "cloudflareinsights" not in page and "api/visits" not in page, "tracking in the homepage source"
    (HUB / "catalogue-redesign.html").write_text(page)
    used = {p.name for p in MEDIA.iterdir()}
    print(f"hub/catalogue-redesign.html {len(page.encode()) // 1024} KB; media/v23 {sum((MEDIA / n).stat().st_size for n in used) // 1024} KB in {len(used)} files; "
          f"fonts {sum((FONTS / n).stat().st_size for n in ('nf23-newsreader.woff2', 'nf23-newsreader-italic.woff2', 'nf23-public-sans.woff2')) // 1024} KB; sources {works}/{ideas}")


if __name__ == "__main__":
    main()
