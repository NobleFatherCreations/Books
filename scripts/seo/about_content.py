#!/usr/bin/env python3
"""The owner's bio ("Who made this") from content/about.md, as HTML, for the homepage section and /about.

Edit content/about.md, never the output. Only the part after "## Full page" is published; the part after
"## About page only" goes on /about alone.
Placeholders in the Markdown:
  [tell me how it helped you]           -> a link to CONTACT (the homepage feedback box)
  [the tip jar]                         -> a link to the homepage's Support the work section
  [the Noble Father Creations wordmark] -> the wordmark image
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "content/about.md"
INSTAGRAM = "https://www.instagram.com/dapperdad_nfc/"
THREADS = "https://www.threads.net/@dapperdad_nfc"
TIKTOK = "https://www.tiktok.com/@noblefathercreatorsource"
FACEBOOK = "https://www.facebook.com/share/17yiyiuK6P/"   # owner's own contact block (13 Dec 2026), tracking parameter dropped
EMAIL = "dapperdadnfc@gmail.com"   # corrections and contact (owner, round 1, 13 Dec 2026)
CONTACT = "/#feedback"   # owner 13 Dec 2026: feedback goes to the homepage feedback box (was TikTok)
SOCIAL = [("Instagram", INSTAGRAM, "@dapperdad_nfc"), ("Threads", THREADS, "@dapperdad_nfc"), ("TikTok", TIKTOK, "@noblefathercreatorsource"),
          ("Facebook", FACEBOOK, "Noble Father Creations")]
WORDMARK = '<img class="ab-wordmark" src="/media/v18/wordmark.webp" width="{w}" height="{h}" alt="Noble Father Creations" loading="lazy" decoding="async">'


def _inline(s):
    s = html.escape(s, quote=False)
    s = s.replace("[tell me how it helped you]", f'<a href="{CONTACT}">tell me how it helped you</a>')
    s = s.replace("[the tip jar]", '<a href="/#support">the tip jar</a>')   # owner, round 4 (13 Dec 2026): the tip line says where the tip jar is
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s


def blocks(about_page=False):
    """(title, html_body) of the full page. title is the page's '# ' heading (plain text).
    The part after "## About page only" (how the books were made) is added only for /about (about_page=True)."""
    md = SRC.read_text()
    md = md.split("## Full page", 1)[1]
    md, _, extra = md.partition("## About page only")
    if about_page:
        md += "\n" + re.sub(r"<!--.*?-->", "", extra, flags=re.S)
    title, out, para, lst = None, [], [], []

    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + "<br>".join(_inline(x) for x in para) + "</p>")
        if lst:
            out.append("<ul>" + "".join(f"<li>{_inline(x)}</li>" for x in lst) + "</ul>")
        para, lst = [], []

    for line in md.splitlines():
        t = line.strip()
        if not t:
            flush(); continue
        if t.startswith("# "):
            flush(); title = t[2:].strip(); continue
        if t.startswith("### "):
            flush(); out.append(f"<h4>{_inline(t[4:])}</h4>"); continue
        if t.startswith("## "):
            flush(); out.append(f"<h3>{_inline(t[3:])}</h3>"); continue
        if t == "---":
            flush(); out.append('<hr class="ab-rule">'); continue
        if t.startswith("- "):
            if para: flush()
            lst.append(t[2:]); continue
        if t == "[the Noble Father Creations wordmark]":
            flush(); out.append("{WORDMARK}"); continue
        para.append(t)
    flush()
    return title, "\n".join(out)


def plain_summary():
    """One plain paragraph about the author, for schema descriptions and llms.txt."""
    return ("Shae Stovell is a father of four and the founder of Noble Father Creations. After someone used his trust and "
            "loyalty against him, he wrote his way through it, and the writing became fourteen free books and the Pattern "
            "Decoder (335 manipulation and control tactics in plain words), built every day for almost two years. "
            "He is not a therapist or lawyer; where research exists he names it, and where he speaks from his own life or "
            "faith he says so. Everything is free: no sign-up, no ads, no tracking beyond a single anonymous visit count. A feedback box on the homepage keeps what people choose to send.")


if __name__ == "__main__":
    t, b = blocks()
    print(t); print(len(b), "chars")
