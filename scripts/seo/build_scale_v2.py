#!/usr/bin/env python3
"""The Weighing, v5: build the book from content/scale-v2 (plan.json + NN-*.md) on the shared shell (scripts/book/shell.py).

Run:  python3 scripts/seo/build_scale_v2.py [--og]
Writes library/scale/: index.html (cover, contents, toolbox, updates), one page per chapter and tool, contents.html,
search.html (offline, nothing sent anywhere), all.html (whole book on one page), sitemap.xml. Old #/c/N, #/card and
#/limits links are forwarded to their new pages. Skin: interim (the v4 brass on dark); the v5 look comes from the design phase.
"""
import html
import os
import json
from urllib.parse import quote
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seo_common as S
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "book"))
import shell as SH
from shell import smart, inline, telify, md, split_sources, plain, ico, mask, ICONS  # noqa: F401
import importlib.util as _iu

ROOT = S.ROOT
SRC = ROOT / "content/scale-v2"
OUT = ROOT / "library/scale"
BASE = "/scale"
URL = S.DOMAIN + BASE
PLAN = json.loads((SRC / "plan.json").read_text())
OLD = json.loads((SRC / "old_routes.json").read_text())
CH = {c["slug"]: c for c in PLAN["chapters"]}
ORDER = [c["slug"] for c in PLAN["chapters"]]
PARTS = {p["id"]: p for p in PLAN["parts"]}
SH.BASE = BASE
ROMAN = {"i": "I", "ii": "II", "iii": "III", "iv": "IV", "v": "V", "vi": "VI"}
NOT_MOVEMENTS = ("start", "tools", "appendix")
TOOLS = next((p["id"] for p in PLAN["parts"] if p["id"] in ("tools", "appendix")), None)

spec = _iu.spec_from_file_location("nf_catalogue", ROOT / "scripts/nf-catalogue.py")
CAT = _iu.module_from_spec(spec); spec.loader.exec_module(CAT)

BOOK = {
    "slug": "scale", "title": "The Weighing", "version": "v5.10",
    "description": ("A free book on how to be right about people: telling manipulation from ordinary conflict, "
                    "weighing evidence, checking your own read, and trusting again."),
    "genre": ["Psychology", "Critical thinking", "Self-help"],
    "about": ["Discernment", "Manipulation", "Cognitive bias", "Evidence", "Healthy conflict", "Coercive control",
              "Recognising abuse", "Trust"],
    "keywords": ["is it manipulation", "am I being manipulated", "am I overreacting", "red flag or normal",
                 "gut feeling or anxiety", "healthy conflict vs abuse", "free book"],
    "notice_short": ("A thinking tool, not a diagnosis, legal or therapeutic advice. If you are in danger, contact your local "
                     "emergency services."),
}

# Interim skin: the v4 brass on dark, one accent per movement. Replaced in the design phase (DESIGN-STATE.md).
SKY = {
    "start": ("#1a1712", "#3a3122", "#d8b46a"), "i": ("#1a1712", "#3a3122", "#d8b46a"),
    "ii": ("#19170f", "#3b3320", "#dcb66c"), "iii": ("#181710", "#3c3420", "#d9bb72"),
    "iv": ("#17170f", "#3b3521", "#d6bf78"), "v": ("#171710", "#3a3624", "#d2c27e"),
    "vi": ("#161711", "#383826", "#cfc585"), "tools": ("#1b1914", "#36302a", "#d0b894"),
    "appendix": ("#1b1914", "#36302a", "#d0b894"),
}


def parse():
    return SH.parse(SRC)


MANIFEST = json.loads((ROOT / "site_manifest.json").read_text())
CRISIS = {"when-weighing-stops", "before-you-test-is-testing-safe", "this-book-in-the-wrong-hands"}   # byline only (06-ABOUT, rules)
TEL_PAGES = {"when-weighing-stops"}


# ---------------------------------------------------------------- page frame
FONTS = (f"@font-face{{font-family:'Public Sans';font-weight:100 900;font-style:normal;font-display:swap;src:url({BASE}/f/publicsans-var.woff2) format('woff2')}}"
         f"@font-face{{font-family:'Public Sans';font-weight:100 900;font-style:italic;font-display:swap;src:url({BASE}/f/publicsans-italic-var.woff2) format('woff2')}}"
         f"@font-face{{font-family:'Bricolage';font-weight:500 800;font-style:normal;font-display:swap;src:url({BASE}/f/bricolage-500-800.woff2) format('woff2')}}"
         # size-matched fallbacks so the swap doesn't move the page (the 0.3 layout shift, R1)
         "@font-face{font-family:'PS-fallback';src:local('Arial'),local('Helvetica'),local('Liberation Sans');size-adjust:104%;ascent-override:95%;descent-override:24%}"
         "@font-face{font-family:'BG-fallback';src:local('Arial Black'),local('Arial Bold'),local('Liberation Sans Bold');size-adjust:92%;ascent-override:100%;descent-override:26%}")
FONT_FILES = ["publicsans-var.woff2", "publicsans-italic-var.woff2", "bricolage-500-800.woff2"]   # tools/fonts/web-scale -> library/scale/f

CSS = """
:root{color-scheme:dark;--night:#110e19;--panel:#1a1527;--panel2:#221c33;--fg:#efe9f4;--fg2:#bdb3cc;--line:#2f2842;
--disp:'Fraunces',Georgia,serif;--body:'Fraunces',Georgia,serif;--sans:var(--body)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:76px}
body{margin:0;background:var(--night);color:var(--fg);font:400 1.15rem/1.68 var(--body);text-rendering:optimizeLegibility}
a{color:var(--acc);text-underline-offset:.2em;text-decoration-thickness:1px}a:hover{color:#fff}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:0;background:#fff;color:#000;padding:12px 16px;z-index:10000}.skip:focus{left:8px;top:8px}
.bar{position:sticky;top:0;z-index:9000;display:flex;align-items:center;gap:6px;padding:6px 88px 6px 12px;min-height:60px;
background:rgba(17,14,25,.94);backdrop-filter:saturate(1.2) blur(8px);border-bottom:1px solid var(--line);font-family:var(--sans)}
.bar .home{font:400 1.2rem/1 var(--disp);color:var(--fg);text-decoration:none;margin-right:auto;padding:12px 4px;white-space:nowrap}
.bar a.b,.bar button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;min-width:44px;padding:0 12px;border-radius:8px;
border:1px solid var(--line);background:transparent;color:var(--fg);font:600 .95rem/1 var(--sans);text-decoration:none;cursor:pointer}
.bar .leave{background:#7a2730;border-color:#a33a45;color:#fff;min-width:84px}
.bar .leave:hover{background:#962f3a}
.nf-seal{top:8px!important;bottom:auto!important;right:10px!important;width:46px!important;height:46px!important;font-size:15px!important}
.sky{background:linear-gradient(180deg,var(--s1),var(--s2));position:relative;padding:28px 16px 64px;overflow:hidden}
.sky::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:linear-gradient(90deg,transparent,var(--acc),transparent);opacity:.7}
.sky::before{content:"";position:absolute;left:50%;bottom:-48px;width:calc(360px + var(--dawn) * 900px);max-width:180vw;height:96px;transform:translateX(-50%);
background:radial-gradient(closest-side,color-mix(in srgb,var(--acc) 45%,transparent),transparent);opacity:calc(.3 + var(--dawn) * .6);pointer-events:none}
.sky .in,.wrap{max-width:44rem;margin:0 auto;position:relative}
.loc{font:italic 400 .98rem/1.4 var(--sans);color:#f5ecef;margin:0 0 12px}
.loc a{color:inherit;display:inline-block;padding:13px 0;margin:-13px 0}
h1{font:400 clamp(2.1rem,1.5rem + 3vw,3.1rem)/1.1 var(--disp);margin:0 0 12px;color:#fff;text-wrap:balance}
.q{font-style:italic;color:#f1e9ee;margin:0;font-size:1.15rem;max-width:36rem}
main{padding:0 16px 64px}
.short{max-width:44rem;margin:-18px auto 32px;position:relative;background:var(--panel);border:1px solid var(--line);border-left:4px solid var(--acc);
border-radius:12px;padding:16px 20px}
.short .lab{font:700 .78rem/1 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--acc);margin:0 0 8px}
.short p{margin:0;font-size:1.2rem;line-height:1.6}
article{max-width:44rem;margin:0 auto}
article h2{font:400 1.65rem/1.25 var(--disp);margin:2.2em 0 .5em;color:#fff;text-wrap:balance;scroll-margin-top:76px}
article h3{font:700 1.15rem/1.3 var(--body);margin:1.6em 0 .4em}
article p,article li{max-width:66ch}
article p{margin:0 0 1em}
article ul,article ol{padding-left:1.3em;margin:0 0 1.2em}article li{margin:.35em 0}
ul.checks{list-style:none;padding:0}ul.checks li{margin:0;border-bottom:1px solid var(--line)}
blockquote{margin:1.6em 0;padding:0}
blockquote.pull{border-left:3px solid var(--acc);padding:4px 0 4px 20px;font:italic 400 1.3rem/1.5 var(--body);color:#fff}
blockquote.pull p{margin:0 0 .5em}
blockquote.say{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:14px 18px}
blockquote.say p{margin:.3em 0}blockquote.say strong{color:var(--acc);font-family:var(--sans);font-size:.85rem;letter-spacing:.04em;text-transform:uppercase}
.tbl{overflow-x:auto;margin:1.4em 0;border:1px solid var(--line);border-radius:8px}
table{border-collapse:collapse;width:100%;font-size:1rem;line-height:1.45}th,td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
th{font:700 .85rem/1.3 var(--sans);letter-spacing:.03em;color:var(--fg2);background:var(--panel)}
details.sources{max-width:44rem;margin:2.5em auto 0;border-top:1px solid var(--line);padding-top:12px;font-size:1rem}
details.sources summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font:600 1rem/1 var(--sans);color:var(--fg2)}
details.sources ul{color:var(--fg2);padding-left:1.2em}details.sources li{margin:.4em 0}
.next{max-width:44rem;margin:40px auto 0}
.next h2{font:700 .8rem/1 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--fg2);margin:0 0 12px}
.next ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.next a{display:block;padding:14px 16px;border:1px solid var(--line);border-radius:12px;text-decoration:none;color:var(--fg);background:var(--panel)}
.next a small{display:block;color:var(--fg2);font:600 .78rem/1.3 var(--sans);letter-spacing:.05em;text-transform:uppercase;margin-bottom:4px}
.next a:hover{border-color:var(--acc)}
.byline{max-width:44rem;margin:32px auto 8px;font-size:.88rem;color:var(--fg2)}
.notice{max-width:44rem;margin:-16px auto 28px;font-size:.92rem;color:var(--fg2)}
footer{border-top:1px solid var(--line);padding:28px 16px 96px;font-size:.95rem;color:var(--fg2)}
footer .wrap p{margin:0 0 10px}footer nav{display:flex;flex-wrap:wrap;gap:4px 18px}footer nav a{display:inline-flex;min-height:44px;align-items:center}
/* home */
.cover{display:flex;flex-direction:column;align-items:center;text-align:center;padding:36px 16px 44px}
.cover img{width:min(44vw,200px);height:auto;border-radius:4px;box-shadow:0 22px 50px rgba(0,0,0,.45);margin:0 0 24px}
.cover .q{margin:0 auto}
.safe{position:relative;max-width:44rem;margin:-14px auto 28px;background:#2a1520;border:1px solid #6d2a36;border-radius:12px;padding:14px 18px;font-size:1.02rem}
.safe a{color:#ffd6c8;font-weight:700}
.sec{max-width:44rem;margin:0 auto 44px}
.sec>h2{font:400 1.8rem/1.2 var(--disp);color:#fff;margin:0 0 6px}
.sec>p.lede{color:var(--fg2);margin:0 0 18px}
.where{display:grid;grid-template-columns:1fr;gap:10px;list-style:none;margin:0;padding:0}
@media (min-width:620px){.where{grid-template-columns:1fr 1fr}}
.where a{display:flex;align-items:center;min-height:56px;padding:12px 16px;border-radius:12px;background:var(--panel);border:1px solid var(--line);
color:var(--fg);text-decoration:none;font:600 1.05rem/1.3 var(--sans)}
@media (hover:hover) and (pointer:fine){.where a:hover{border-color:var(--acc)}}
details.more{margin-top:10px}details.more summary{cursor:pointer;min-height:48px;display:flex;align-items:center;font-weight:600;color:var(--acc)}details.more summary::before{content:"▸";margin-right:10px;transition:transform .2s var(--ease-out)}details.more[open] summary::before{transform:rotate(90deg)}details.more .where{margin-top:8px}
form.find{display:flex;gap:8px}form.find input{flex:1;min-width:0;min-height:48px;padding:0 14px;border-radius:8px;border:1px solid var(--line);background:#0c0a13;color:var(--fg);font:1.05rem var(--sans)}
form.find button{min-height:48px;padding:0 18px;border-radius:8px;border:0;background:var(--acc);color:#1a1020;font:700 1rem var(--sans);cursor:pointer}
.path{list-style:none;margin:0;padding:0 0 0 26px;position:relative}
.path::before{content:"";position:absolute;left:8px;top:10px;bottom:10px;width:2px;background:linear-gradient(180deg,#3a2346,#a27d76)}
.path>li{position:relative;margin:0 0 26px}
.path>li::before{content:"";position:absolute;left:-24px;top:10px;width:14px;height:14px;border-radius:50%;background:var(--pa);box-shadow:0 0 0 4px var(--night)}
.path h3{font:400 1.4rem/1.25 var(--disp);margin:0 0 2px;color:#fff}.path h3 small{display:block;font:700 .75rem/1.4 var(--sans);letter-spacing:.08em;color:var(--pa)}
.path ol{list-style:none;margin:8px 0 0;padding:0}.path ol li{border-top:1px solid var(--line)}
.path ol a{display:block;padding:10px 0;text-decoration:none;color:var(--fg)}.path ol a span{color:var(--fg2);font-size:.95rem;display:block}
.path ol a b{font-weight:600}
.results{list-style:none;padding:0;margin:20px 0 0}.results li{border-top:1px solid var(--line)}.results a{display:block;padding:12px 0;text-decoration:none;color:var(--fg)}
.results a span{display:block;color:var(--fg2);font-size:.95rem}
@media (max-width:420px){body{font-size:1.1rem}.bar .home{font-size:1.05rem}.bar a.b{padding:0 9px}}
details.sources summary::before{content:"▸";display:inline-block;margin-right:10px;transition:transform .2s var(--ease-out)}details.sources[open] summary::before{transform:rotate(90deg)}
:root{--ease-out:cubic-bezier(.23,1,.32,1)}
a,.bar a.b,.bar button,.where a,.next a,.find button{transition:color .2s ease,background-color .2s ease,border-color .2s ease,transform .16s var(--ease-out)}
.bar a.b:active,.bar button:not(.leave):active,.where a:active,.next a:active,.find button:active{transform:scale(.97)}
.callnow{list-style:none;margin:16px 0 24px;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}.callnow a{display:flex;flex-direction:column;justify-content:center;min-height:64px;padding:10px 14px;border-radius:12px;background:#7a2730;border:1px solid #a33a45;color:#fff;text-decoration:none;font-size:.95rem;line-height:1.25}.callnow b{font-size:1.5rem}\na.tel{white-space:nowrap;font-weight:700;display:inline-block;padding:6px 2px;margin:-6px 0}
@media (prefers-reduced-motion:reduce){*{transition-property:color,background-color,border-color!important}}
@media print{.sky::before{display:none}.notice,.byline,th,td,.lede{color:#333!important}article a[href^="http"]::after{content:" (" attr(href) ")";font-size:.85em}.bar,.nf-seal,#nf-chrome,.next,footer nav,.skip{display:none!important}body{background:#fff;color:#000}.sky{background:none;color:#000}h1,.q,article h2,.loc{color:#000}a{color:#000}.short,blockquote.say{background:#fff;border-color:#999}}
"""

# ---------------------------------------------------------------- v6 design: A "Notes on the table" + C's cover tiles
SC = "font-variant-caps:all-small-caps;letter-spacing:.07em;font-weight:700;"
CSS += f"""
/* v6: the hour on every page (sky band, horizon rules, accent edges) */
.bar{{border-bottom-color:transparent}}
.bar::after{{content:"";position:absolute;left:0;right:0;bottom:-1px;height:3px;pointer-events:none;background:linear-gradient(90deg,var(--s1),var(--s2) 22%,var(--acc) 50%,var(--s2) 78%,var(--s1))}}
.sky{{background:linear-gradient(180deg,var(--s1) 0%,var(--s2) 78%,color-mix(in srgb,var(--s2) 78%,var(--acc)) 100%)}}
article>h2::before,.blk-sheet>h2::before{{content:"";display:block;height:1px;margin:0 0 1.1em;background:linear-gradient(90deg,transparent,color-mix(in srgb,var(--acc) 80%,transparent) 50%,transparent)}}
.blk-sheet>h2:first-of-type::before{{display:none}}
article .blk{{margin:2.5rem 0;position:relative}}
article .blk h2{{font:400 1.45rem/1.25 var(--disp);color:#fff;margin:0 0 .5em;scroll-margin-top:76px}}
article .blk>:last-child{{margin-bottom:0}}
.blk-action::before,.blk-scene::before,.blk-sheet::before{{display:block;font-family:var(--sans);font-size:1rem;line-height:1.2;{SC}margin:0 0 10px}}
/* action: an index card with a hand-drawn circle */
article .blk-action{{background-color:#2a2232;border-top:3px solid var(--acc);border-radius:4px 4px 12px 12px;padding:18px 20px 20px;
box-shadow:0 18px 32px -18px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.04)}}
.blk-action::before{{content:"One small step";color:var(--acc)}}
article .blk-action h2{{position:relative;padding-left:42px}}
article .blk-action h2::before{{content:"";position:absolute;left:2px;top:.1em;width:26px;height:26px;border:2px solid var(--acc);
border-radius:54% 44% 57% 43% / 46% 56% 44% 54%;transform:rotate(-9deg);box-shadow:1px 1px 0 0 color-mix(in srgb,var(--acc) 35%,transparent)}}
article .blk-action p{{color:#f3edf6;background:linear-gradient(180deg,transparent calc(1lh - 5px),rgba(239,233,244,.11) calc(1lh - 5px),rgba(239,233,244,.11) calc(1lh - 4px),transparent calc(1lh - 4px)) 0 0/100% 1lh repeat-y}}
/* decoder: two voices as chat bubbles, Copy on the reply */
article .blk-decoder{{background:#1c1727;border:1px solid color-mix(in srgb,var(--acc) 30%,#2c2539);border-radius:20px;padding:16px 14px}}
.dv-p{{display:flex;flex-direction:column;gap:12px}}
article .dv{{margin:0;max-width:none}}
.dv-l,.dv-t{{display:block}}
.dv-say{{align-self:flex-start;max-width:90%;background:#2e2839;border-radius:20px 20px 20px 6px;padding:12px 16px}}
.dv-why{{align-self:stretch;color:var(--fg2);font-style:italic;padding:0 10px 0 14px;border-left:2px solid #3b3349;margin:2px 8px!important}}
.dv-why a{{color:var(--acc)}}
.dv-reply{{align-self:flex-end;max-width:90%;display:flex;flex-direction:column;background:var(--acc);color:#1c1322;border-radius:20px 20px 6px 20px;padding:12px 16px 10px}}
.dv-l{{font-family:var(--sans);font-size:1rem;line-height:1.3;{SC}color:var(--fg2);margin:0 0 2px}}
.dv-reply .dv-l{{color:#4a2733}}
.dv-h{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0 0 4px}}.dv-h .dv-l{{margin:0}}
.dv-copy{{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;min-width:44px;cursor:pointer;font:600 1rem/1 var(--sans);
flex:none;padding:0 16px;border-radius:999px;border:1px solid rgba(28,19,34,.45);background:rgba(28,19,34,.07);color:#1c1322}}
.dv-copy::before{{content:"";width:16px;height:16px;background:currentColor;{mask('copy')}}}
.dv-copy:hover{{background:rgba(28,19,34,.16)}}
.dv-copy:focus-visible{{outline-color:#1c1322}}
/* honest: recessed, private, a small lamp */
article .blk-honest{{background:radial-gradient(110% 70% at 100% 0%,color-mix(in srgb,var(--acc) 15%,transparent),transparent 62%),#0b0911;
border-radius:20px;padding:22px 20px;box-shadow:inset 0 4px 14px rgba(0,0,0,.75),inset 0 0 0 1px rgba(255,255,255,.035)}}
.blk-honest::before{{content:"";position:absolute;right:18px;top:20px;width:26px;height:26px;background:var(--acc);{mask('lamp')}}}
article .blk-honest h2{{padding-right:40px}}
article .blk-honest p:first-of-type{{color:var(--fg2)}}
/* scene: a softer paper tone, in italics */
article .blk-scene{{background:#251f2e;border:1px solid #362e43;border-left:3px solid color-mix(in srgb,var(--acc) 55%,#362e43);border-radius:4px 16px 16px 16px;padding:18px 20px 20px}}
.blk-scene::before{{content:"A made-up story";color:#d8cde4}}
article .blk-scene p{{font-style:italic;color:#e9e2f0}}
article .blk-scene p:first-of-type{{color:var(--fg2)}}
/* bridge: a signpost */
article .blk-bridge{{border-top:1px dashed #3d3550;border-bottom:1px dashed #3d3550;padding:16px 0 16px 46px}}
.blk-bridge::before{{content:"";position:absolute;left:4px;top:18px;width:28px;height:28px;background:var(--acc);{mask('signpost')}}}
article .blk-bridge a{{font-size:1.12em;{SC}white-space:nowrap}}
article .blk-bridge a::after{{content:"";display:inline-block;width:18px;height:18px;margin-left:6px;vertical-align:-3px;background:currentColor;{mask('arrow')}}}
/* sheet: cut along the dashes */
article .blk-sheet{{border:2px dashed color-mix(in srgb,var(--fg2) 55%,transparent);border-radius:8px;padding:18px 18px 12px;background:#16121e}}
.blk-sheet::before{{content:"Printable sheet";color:var(--fg2);padding-left:30px;min-height:22px;background:{ico('printer', '#bdb3cc')} left center/22px no-repeat}}
.blk-sheet::after{{content:"";position:absolute;right:28px;top:-14px;width:28px;height:26px;background:var(--night) {ico('scissors', '#bdb3cc')} center/22px no-repeat}}
article .blk-sheet h2{{font-size:1.3rem;margin:1.3em 0 .3em}}
article .blk-sheet h2:first-of-type{{margin-top:.2em}}
article .blk-sheet ul.checks li{{border-bottom-color:#2d2639}}
""" + SH.SHELL_CSS + f"""/* Just the steps: keep the short answer, the step, the decoder, safety links, lists and tables */
.steps article>:not(.blk-action):not(.blk-decoder):not(ul):not(ol):not(.tbl):not(h2:has(+ul,+ol,+.tbl)):not(p:has(a.tel,a[href$="/if-youre-not-safe-right-now"],a[href$="/find-help"],a[href$="/when-its-more-than-aftermath"])),
.steps details.sources{{display:none}}
@media print{{@page{{margin:14mm}}html{{background:#fff;color-scheme:light}}.sky{{background:none!important;padding-bottom:16px}}.sky .loc,.sky .q,.by{{color:#000!important}}footer,.end,.end a{{color:#333!important}}.short{{margin-top:8px}}.prog,.rail,.dock,.tools,.otp,.share,.dv-copy,.bar::after,footer .disc{{display:none!important}}
article>h2::before{{background:#999}}article .blk-sheet{{border-color:#000;background:none;break-before:page;break-after:page}}.blk-sheet::after{{background-color:#fff}}
.blk-sheet::before{{color:#000}}article .blk-sheet ul.checks li{{border-bottom-color:#999;break-inside:avoid}}
ul.checks input{{background:none!important;border-color:#000!important}}
article .blk-action,article .blk-scene,article .blk-honest,article .blk-decoder{{background:none;box-shadow:none;border:1px solid #999;break-inside:avoid}}
.dv-say,.dv-reply{{background:#eee;color:#000}}.dv-l,.dv-why,article .blk p,article .blk h2,.by,.by a{{color:#000!important}}}}
"""

COVER_CSS = "".join(f'.where.tiles a[href$="#{k}"]{{--ico:{ico(v)}}}' for k, v in {
    "i-left-in-the-last-few-days": "door", "they-keep-contacting-me": "msg", "we-have-children-together": "users",
    "theres-a-court-case": "scale", "i-dont-feel-safe": "shield", "i-cant-stop-thinking-about-them": "moon"}.items()) + f"""
/* C's cover tiles: each choice a different hour of the night */
.where.tiles li,.more .where li{{display:flex}}.where.tiles a,.more .where a{{flex:1}}
.where.tiles{{grid-template-columns:1fr 1fr;gap:10px}}
.where.tiles a{{flex-direction:column;align-items:flex-start;justify-content:space-between;gap:14px;min-height:120px;padding:14px;
border:1px solid rgba(255,255,255,.1);border-radius:18px;color:#fff;font-size:1.1rem;line-height:1.28;background:linear-gradient(165deg,var(--t2),var(--t1))}}
.where.tiles a::before{{content:"";width:28px;height:28px;background:#fff;opacity:.92;-webkit-mask:var(--ico) center/contain no-repeat;mask:var(--ico) center/contain no-repeat}}
.where.tiles li:nth-child(1) a{{--t1:#1b1430;--t2:#3a2346}}.where.tiles li:nth-child(2) a{{--t1:#171630;--t2:#3d2c57}}
.where.tiles li:nth-child(3) a{{--t1:#141c36;--t2:#2e3c64}}.where.tiles li:nth-child(4) a{{--t1:#13203a;--t2:#2d4668}}
.where.tiles li:nth-child(5) a{{--t1:#2a1520;--t2:#5a2633}}.where.tiles li:nth-child(6) a{{--t1:#1a2e48;--t2:#4b5068}}
@media (hover:hover) and (pointer:fine){{.where.tiles a:hover{{border-color:var(--acc)}}}}
.more .where{{grid-template-columns:1fr 1fr}}
.more .where a{{min-height:64px;padding:10px 12px;font-size:1.1rem;line-height:1.28;border-radius:12px;background:linear-gradient(165deg,#2a2440,#1a1527)}}
"""

# The Weighing's own fixes on top of the inherited skin: long sister-book titles and printable blank lines must wrap on phones
CSS += "article .blk-warn{border:1.5px solid var(--accent,#ffd23f);border-radius:12px;padding:14px 18px;background:rgba(255,210,63,.07)}article .blk-warn.blk-danger{border-color:#e0605a;background:rgba(224,96,90,.10)}article .blk-warn .blk-k{font-weight:700;margin-top:0}article .blk-warn p:last-child{margin-bottom:0}"
CSS += ".aboutauthor{max-width:44rem;margin:2.2em auto 0;padding-top:12px;border-top:1px solid var(--line)}.aboutauthor h2{margin-top:0}.results li.nomatch{display:block}.results li.nomatch a{display:inline;padding:0;font:inherit;min-height:0}.sfn{margin:.9em 0}.safe-tag{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:3px 10px;border:1.5px solid var(--accent,#ffd23f);border-radius:999px;font:600 .85rem/1 var(--sans);color:var(--fg);text-decoration:none;background:transparent}.safe-tag:hover,.safe-tag:focus-visible{background:var(--accent,#ffd23f);color:#111}.srclist{padding-left:1.4em}.srclist li{margin:.7em 0}.srclist .cited{display:block;color:var(--fg2);font-size:.9rem}"
CSS += "article .blk-bridge a{white-space:normal}article .blk-sheet p,article .blk-sheet li{overflow-wrap:anywhere}"
CSS += (ROOT / "design/scale-v5/skin-b.css").read_text()   # v5.1 look B, Plain Speech (owner pick 2026-11-24)
SKIN = os.environ.get("SKIN", "v8")   # live look since 1 Dec: v8 (default from 13 Dec; the v5.7 repo build had fallen back to b by mistake). Review options: a (Instrument), b (Plain Speech), c (Ledger), d (Dial), core (v7 Gauge Plate, design/scale-v7/)
V8 = SKIN == "v8"
CORE = SKIN in ("core", "v8")
if SKIN not in ("b", "core", "v8"):
    CSS += (ROOT / f"design/scale-v6/skin-{SKIN}.css").read_text()

JS = SH.js(OLD['chapters'], OLD['routes'], BASE)
JS += """<script>(function(){function txt(e){return e.textContent.replace(/\\s+/g," ").trim()}
document.querySelectorAll(".blk-tool").forEach(function(c){var b=document.createElement("button");b.type="button";b.className="copycard";b.textContent="Copy this card";b.addEventListener("click",function(){var n=c.querySelector(".blk-k"),w=c.querySelector(".when"),a=c.querySelector(".ask");var s=[n&&txt(n),w&&txt(w),a&&txt(a)].filter(Boolean).join("\\n");var done=function(){b.textContent="Copied";setTimeout(function(){b.textContent="Copy this card"},1600)};if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(s).then(done,function(){})}});c.appendChild(b)});
document.querySelectorAll("ul.sort").forEach(function(u){var all=u.querySelectorAll("details");if(all.length<3)return;var s=document.createElement("p");s.className="sort-count";s.setAttribute("role","status");s.setAttribute("aria-live","polite");u.parentNode.insertBefore(s,u);var upd=function(){var n=u.querySelectorAll("details[open]").length;s.textContent=n?n+" of "+all.length+" checked":""};all.forEach(function(d){d.addEventListener("toggle",upd)})})})();</script>"""
JS += """<script>(function(){document.querySelectorAll(".blk-check").forEach(function(b){var box=b.nextElementSibling;if(!box||!box.classList.contains("blk-danger"))return;var l=document.createElement("p");l.className="gate-live";l.setAttribute("role","status");b.appendChild(l);b.addEventListener("change",function(){var on=b.querySelector("input:checked");box.classList.toggle("is-on",!!on);l.textContent=on?"You ticked a line. Don\u2019t test. Read the box below.":""})})})();</script>"""
JS += """<script>(function(){var y=0,q=false;function on(){var c=window.scrollY;if(c>140&&c>y+6)document.body.classList.add("bar-hide");else if(c<y-6||c<=140)document.body.classList.remove("bar-hide");y=c;q=false}
addEventListener("scroll",function(){if(!q){q=true;requestAnimationFrame(on)}},{passive:true});
document.addEventListener("focusin",function(e){if(e.target.closest&&e.target.closest(".bar"))document.body.classList.remove("bar-hide")})})();</script>"""
JS += """<script>(function(){
document.querySelectorAll('ol.path>li[id^="part-"]').forEach(function(li){var h=li.querySelector('h3'),ol=li.querySelector('ol');if(!h||!ol)return;
var d=document.createElement('details'),s=document.createElement('summary');s.innerHTML=h.innerHTML+'<span class="cnt">'+ol.children.length+' chapters</span>';
d.id=h.id;h.removeAttribute('id');d.appendChild(s);d.appendChild(ol);h.replaceWith(d);if(location.hash==='#'+li.id)d.open=true;});
document.querySelectorAll('ul.sort').forEach(function(ul){var it=[].slice.call(ul.children);if(it.length<=5)return;
it.forEach(function(li,i){if(i>=4)li.classList.add('batch-hidden');});var b=document.createElement('button');b.type='button';b.className='sort-more';
function l(){var n=ul.querySelectorAll('.batch-hidden').length;b.textContent=n?('Show '+Math.min(4,n)+' more'+(n>4?' ('+n+' left)':'')):'';b.hidden=!n;}
b.addEventListener('click',function(){[].slice.call(ul.querySelectorAll('.batch-hidden'),0,4).forEach(function(li){li.classList.remove('batch-hidden');});l();});ul.after(b);l();});
window.addEventListener('beforeprint',function(){document.querySelectorAll('.batch-hidden').forEach(function(li){li.classList.remove('batch-hidden');});document.querySelectorAll('.path details').forEach(function(d){d.open=true;});});
})();</script>"""


def house():
    return SH.house("scale")


_jb = _iu.spec_from_file_location("build_jsbook", ROOT / "scripts/seo/build_jsbook.py")
JB = _iu.module_from_spec(_jb); _jb.loader.exec_module(JB)


def labels(h):
    """Box labels are reader text in this book ("The exercise", "Rule one"): print them as the box's first line."""
    def one(m):
        kind, arg = m.group(1), html.unescape(m.group(2))
        danger = arg.startswith("danger")
        arg = arg[6:].strip() if danger else arg
        cls = f"blk blk-{kind}" + (" blk-danger" if danger else "")
        if kind == "bridge":   # "book:slug" is link data, not reader text (R1 2026-11-24: it was printing as a label)
            return f'<div class="{cls}" data-to="{html.escape(arg)}">'
        return f'<div class="{cls}"><p class="blk-k">{html.escape(arg, quote=False)}</p>' if arg else f'<div class="{cls}">'
    h = re.sub(r'<div class="blk blk-(\w+)" data-arg="([^"]*)">', one, h)
    used = set(re.findall(r' id="([^"]+)"', h))

    def h3(m):   # sub-headings get an anchor too, so every heading can be linked to and cited
        hid = S.slugify(plain(m.group(1)), 60)
        while hid in used:
            hid += "-2"
        used.add(hid)
        return f'<h3 id="{hid}">{m.group(1)}</h3>'
    return re.sub(r"<h3>(.*?)</h3>", h3, h)


HOUSE = None


def v8_tbl(body):
    """v8: on a phone each table row stacks, every cell labelled by its column heading (drawn from data-h, so the book's words are not duplicated in the text)."""
    def one(m):
        t = m.group(0)
        head, sep, rest = t.partition("</thead>")
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", head, re.S)]
        if not sep or not heads: return t
        def row(r):
            i = iter(heads)
            return re.sub(r"<td([^>]*)>", lambda c: '<td%s data-h="%s">' % (c.group(1), html.escape(next(i, ""), quote=True)), r.group(0))
        return head + sep + re.sub(r"<tr>.*?</tr>", row, rest, flags=re.S)
    return re.sub(r"<table>.*?</table>", one, body, flags=re.S)


def a11y(body):
    """Weighing-only accessibility fixes (axe 2026-11-24), kept out of shell.py so The Long After stays byte-identical:
    scrollable tables reachable by keyboard, no empty header cells, and FAQ "Read more" links named after their question."""
    n = iter(range(1, 99))
    body = re.sub(r'<div class="tbl"><table>', lambda m: f'<div class="tbl" tabindex="0" role="region" aria-label="Table {next(n)}, scrolls sideways"><table>', body)
    if V8: body = v8_tbl(body)
    body = body.replace("<thead><tr><th></th>", "<thead><tr><td></td>")
    # tool cards: "When ..." and "Ask yourself: ..." are two lines (v5.1 retention card)
    body = re.sub(r'(<div class="blk blk-tool"><p class="blk-k">[^<]*</p>\s*<p>)((?:When|Use this when) [^<]*?)\s+(Ask yourself:)',
                  r'\1<span class="when">\2</span></p><p class="ask">\3', body)
    body = body.replace('<div class="blk blk-ask">\n<p>Ask yourself:', '<div class="blk blk-ask">\n<p class="ask">Ask yourself:')
    return re.sub(r'(<strong>([^<]+\?)</strong>[^<]*)<a href="([^"]+)">Read more</a>',
                  lambda m: f'{m.group(1)}<a href="{m.group(3)}" aria-label="Read more: {m.group(2)}">Read more</a>', body)


def kit_cards(h):
    """The nine tool entries on the kit page become hard-edged cards (same words, new markup): name, 'When', 'Ask yourself'."""
    i = h.find('<h2 id="the-nine-tools')
    if i < 0:
        return h
    j = h.find("<h2", i + 10)
    seg = h[i:j]
    def card(m):
        return (f'<p class="kc"><strong>{m.group(1)}</strong><span class="when">{m.group(2)}</span>'
                f'<span class="ask">Ask yourself:{m.group(3)}</span></p>')
    seg2 = re.sub(r"<p><strong>(<a [^>]*>[^<]*</a>)</strong>\s*((?:When|Use this when) .*?)\s*Ask yourself:(.*?)</p>", card, seg)
    seg2 = re.sub(r"(<h3[^>]*>.*?</h3>)((?:\s*<p class=\"kc\">.*?</p>)+)", r'\1<div class="kc-grid">\2</div>', seg2, flags=re.S)
    h = h[:i] + seg2 + h[j:]
    a = h.find('<h2 id="every-question-by-movement">')
    if a >= 0:
        mm = re.search(r"<(?:section|h2)\b", h[a + 10:])
        b = a + 10 + mm.start() if mm else len(h)
        h = h[:a] + '<div class="kit-extra">' + h[a:b] + "</div>" + h[b:]
    return h


SAFE_SVG = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false"><path d="M8 1.5 15 14H1z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M8 6v3.6M8 11.6v.1" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'


# pass B, 13 Dec: one line on the last page naming two sibling books, plain links
RELATED = ('<aside class="end related" aria-label="Other books by the author"><p>If this book helped, two others of mine go with it: '
           '<a href="https://noblefathercreations.com/longafter">The Long After</a>, for what comes after you leave, and '
           '<a href="https://noblefathercreations.com/repair">The Repair</a>, for anyone who has seen their own behaviour here and wants to change it.</p></aside>')


def about_author(heading=True):
    """The short 'Who made this' text from content/about.md (owner 2026-11-30: About the author in the book, same as The Long After; text only, no photo, for shared screens)."""
    txt = (ROOT / "content/about.md").read_text()
    sec = txt.split("## Short version", 1)[1].split("\n---", 1)[0]
    paras = [p.strip() for p in sec.split("\n\n")[1:] if p.strip() and not p.strip().startswith("[Read why")]
    body = "".join(f"<p>{inline(p)}</p>" for p in paras)
    h = '<h2 id="about-the-author">About the author</h2>' if heading else ""
    return (f'<div class="aboutauthor">{h}{body}'
            f'<p>{S.AI_LINE_BOOK} {S.REVIEW_LINE}</p>'   # owner, round 4 (13 Dec 2026)
            f'<p><a href="{MANIFEST["about_url"]}">Read why, and who made this \u2192</a></p></div>')


def safe_badge(h):
    """The `{safe}` token in the text is the book's one safety symbol: a small labelled badge that links to the four safety lines on the start page.
    The label is text, so it survives print, discreet mode and screen readers."""
    tag = (f'<a class="safe-tag" href="{BASE}/what-are-you-trying-to-weigh#four-safety-lines-said-once" '
           f'aria-label="Safety note: read the four safety lines before this step">{SAFE_SVG}<span>Safety note</span></a>')
    h = re.sub(r"<p>\s*\{safe\}\s*</p>", f'<p class="sfn">{tag}</p>', h)
    return h.replace("{safe}", tag)


def sources_html():
    """One list of every source in the book (owner 2026-11-29: sources cited at the end of the book), each with the chapters that cite it."""
    seen = {}
    for s in ORDER:
        _, src = split_sources(META_BODY[s])
        for line in src.splitlines():
            m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*\S)\s*$", line)
            if not m:
                continue
            key = re.sub(r"[^a-z0-9]+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1)).lower()).strip()
            e = seen.setdefault(key, [m.group(1), []])
            if s not in e[1]:
                e[1].append(s)
    items = sorted(seen.values(), key=lambda e: re.sub(r"[^a-z0-9]+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", e[0]).lower()))
    lis = "".join(
        f'<li>{inline(e[0])} <span class="cited">Cited in: ' + ", ".join(f'<a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a>' for s in e[1]) + "</span></li>"
        for e in items)
    inner = (f'<p class="lede">Every source named in the chapters of The Weighing, {len(items)} in all, in one list. Each one says where it is used. '
             'The findings in this book come from this research. The tools are practical aids built from those ideas, each one a tool that may help you think things through; '
             f'see <a href="{BASE}/how-to-use-this-book">how to use this book</a>.</p><ol class="srclist">{lis}</ol>'
             f'<p class="notice" style="margin-top:28px">{BOOK["notice_short"]} <a href="{BASE}/how-to-use-this-book">Full notice</a>.</p>')
    graph = [{"@type": "CollectionPage", "@id": URL + "/sources", "url": URL + "/sources", "name": "The Weighing: Sources",
              "isPartOf": {"@id": URL + "#book"}, "inLanguage": "en", "dateModified": S.TODAY},
             S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), ("The Weighing", URL), ("Sources", URL + "/sources")]),
             S.book_node(BOOK), S.PERSON, S.ORG]
    return simple("Sources", "Every source cited in The Weighing, in one list, with the chapters that use each.", f"{URL}/sources", inner,
                  ld={"@context": "https://schema.org", "@graph": graph})


def whole_sentences(text, n=158):
    """Meta description from the short answer: whole sentences up to n chars; if that is under 110 chars, cut at a word."""
    t = plain(text)
    out = ""
    for sent in re.split(r"(?<=[.?!])\s+", t):
        if len(out) + len(sent) + 1 > n:
            break
        out = (out + " " + sent).strip()
    return out if len(out) >= 110 else S.clip(t, n)


def frame(*, title, desc, url, ld, body, part, robots=None, og_type="article", extra_css=""):
    s1, s2, acc = SKY.get(part, SKY["start"])
    order = list(SKY)
    dawn = round(max(0, order.index(part) - 1) / 6, 2) if part in order and part not in ("tools", "appendix") else 0.1
    hc, hh, hj, beacon = HOUSE
    head = S.head_tags(BOOK, title, desc, url, f"{URL}/og.png", "The Weighing by Shae Stovell, free to read", og_type)
    if robots:
        head = re.sub(r'<meta name="robots"[^>]*>', f'<meta name="robots" content="{robots}">', head)
    body = body.replace('<div class="sky"', '<div class="sky" role="region" aria-label="Title"', 1)
    body = a11y(body)
    return ("<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n" + head +
            f'<meta name="theme-color" content="#111214">\n'
            f'<link rel="preload" href="{BASE}/f/publicsans-var.woff2" as="font" type="font/woff2" crossorigin>\n'
            f'<link rel="preload" href="{BASE}/f/bricolage-500-800.woff2" as="font" type="font/woff2" crossorigin>\n'
            "<script>document.documentElement.className+=' js'</script>\n"
            f"<style>{FONTS}{CSS}{extra_css}:root{{--s1:{s1};--s2:{s2};--acc:{acc};--dawn:{dawn}}}</style>\n{hc}\n"
            + (f'<script type="application/ld+json">{S.ld_json(ld)}</script>\n' if ld else "") + "</head>\n<body>\n"
            '<a class="skip" href="#text">Skip to the text</a>\n'
            f'<header class="bar"><a class="home" href="{BASE}">The Weighing</a>'
            f'<a class="b" href="{BASE}/search">Search</a><a class="b" href="{BASE}/when-weighing-stops">Help</a>'
            '<button class="leave" type="button" data-leave aria-label="Leave this page now">Leave</button></header>\n'
            + body +
            f'\n<footer><div class="wrap"><p>{S.LICENSE_LINE}</p><p>{BOOK["notice_short"]} '
            f'<a href="{BASE}/limits">What this book can\u2019t do</a>.</p>'
            f'<nav aria-label="More"><a href="{BASE}">The Weighing</a><a href="{BASE}/contents">Every chapter</a>'
            f'<a href="{BASE}/search">Search</a><a href="{BASE}/all">The whole book on one page</a><a href="{BASE}/sources">Sources</a><a href="/playbook">The Pattern Decoder</a>'
            f'<a href="/topics">All topics</a><a href="{MANIFEST["about_url"]}">Who made this</a><a href="/">Noble Father Creations</a></nav>'
            '<button class="disc" type="button" data-discreet aria-pressed="false" data-js>Discreet mode</button></div></footer>\n'
            + hh + "\n" + hj + "\n" + JS + "\n" + beacon + "\n</body>\n</html>\n")


def loc_line(c):
    if c["part"] == "start":
        return f'<a href="{BASE}">Start here</a>'
    if c["part"] in ("tools", "appendix"):
        return f'<a href="{BASE}#toolbox">Toolbox</a>'
    p = PARTS[c["part"]]
    n = p["chapters"].index(c["slug"]) + 1
    return f'<a href="{BASE}#part-{c["part"]}">Movement {ROMAN[c["part"]]}: {html.escape(p["title"])}</a>, chapter {n} of {len(p["chapters"])}'


def chapter_no(c):
    if c["part"] in NOT_MOVEMENTS:
        return ""
    n = PARTS[c["part"]]["chapters"].index(c["slug"]) + 1
    return f'<span class="chno" aria-hidden="true">{n:02d}</span>'


def mv_strip(c):
    """Six ticks, one per movement, the current one lit: the book's position drawn in the same yellow ramp as the dial."""
    ids = [x["id"] for x in PLAN["parts"] if x["id"] not in NOT_MOVEMENTS]
    if c["part"] not in ids:
        return ""
    n = ids.index(c["part"]) + 1
    ticks = "".join(f'<i class="{"on" if i <= n else ""}{" now" if i == n else ""}" style="--i:{i}"></i>' for i in range(1, len(ids) + 1))
    return f'<span class="mv" style="--n:{n}" role="img" aria-label="Movement {n} of {len(ids)}">{ticks}</span>'


def crumbs(c, url):
    trail = [("Noble Father Creations", S.DOMAIN + "/"), ("The Weighing", URL)]
    if c["part"] not in NOT_MOVEMENTS:
        trail.append((f"Movement {ROMAN[c['part']]}: {PARTS[c['part']]['title']}", f"{URL}#part-{c['part']}"))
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


def page(slug, ch, pos):
    c = CH[slug]
    m = dict(ch["meta"])
    m.setdefault("question", "")
    m.setdefault("seo", f'{c["title"]}: The Weighing')
    url = f"{URL}/{slug}"
    main, src = split_sources(ch["body"])
    body_html = safe_badge(labels(md(main)))
    if slug == "field-card":
        body_html = kit_cards(body_html)
    dec_html, _ = JB.decoder_block(c["title"], body_html)
    body_html += dec_html
    if slug in TEL_PAGES:
        body_html = telify(body_html)
    if False:
        callnow = ('<ul class="callnow" aria-label="Emergency numbers">'
                     + "".join(f'<li><a href="tel:{n}"><b>{n}</b> {w}</a></li>' for n, w in
                               [("911", "US and Canada"), ("999", "UK"), ("000", "Australia"), ("112", "Ireland and Europe")])
                     + "</ul>")
    else:
        callnow = ""
    src_html = ""
    if src:
        src_html = '<details class="sources"><summary>Sources for this page</summary>' + md(src) + f'<p><a href="{BASE}/sources">Every source in the book, in one list</a></p></details>'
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
           + "".join((stub_tile(slug, k, t) if CORE else f'<li><a href="{BASE}/{t}"><small>{k}</small>{html.escape(CH[t]["title"])}</a></li>') for k, t in links)
           + "</ul></nav>")
    desc = (m.get("desc") or CH.get(c["slug"], {}).get("desc")      # whole sentences only, never cut (pass B, 13 Dec)
            or S.describe([plain(md(m["short"]))], body_html,
                          tail=["From The Weighing by Shae Stovell, free to read online.", "Free to read online."]))
    title = m["seo"]
    node = {"@type": "Chapter", "@id": url + "#chapter", "name": c["title"], "position": pos, "url": url,
            "isPartOf": {"@id": URL + "#book"}, "author": {"@id": S.PERSON["@id"]}, "inLanguage": "en",
            "isAccessibleForFree": True, "license": S.LICENSE_URL, "description": m["short"], "abstract": m["short"],
            "keywords": ", ".join([k for k in [c["keyword"]] + c["keywords2"] if k])}
    if c["keywords2"]:
        node["alternateName"] = c["keywords2"]
    cites = [re.sub(r"[*_]", "", l[2:]).strip() for l in src.splitlines() if l.startswith("- ")] if src else []
    if cites:
        node["citation"] = cites
    graph = [{"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": "en",
              "isPartOf": {"@id": URL + "#book"}, "breadcrumb": {"@id": url + "#crumbs"}, "datePublished": BOOK.get("published", "2026-11-22"), "dateModified": S.TODAY,
              "author": {"@id": S.PERSON["@id"]}, "isAccessibleForFree": True, "license": S.LICENSE_URL,
              "primaryImageOfPage": f"{URL}/og.png", "mainEntity": {"@id": url + "#chapter"}},
             node, dict(crumbs(c, url), **{"@id": url + "#crumbs"}), S.book_node(BOOK), S.PERSON, S.ORG]
    if slug == "questions-people-ask":
        graph[0]["@type"] = ["WebPage", "FAQPage"]
        graph[0]["mainEntity"] = faq_items(main)
    if slug == "a-to-z":
        graph.append({"@type": "DefinedTermSet", "@id": url + "#terms", "name": "The Weighing: terms", "hasDefinedTerm": terms(main)})
    h2s = [(i, plain(t)) for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body_html)]
    mins = max(1, round(len(plain(body_html + " " + m["short"]).split()) / 220))
    jump = "".join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in h2s)
    otp = f'<details class="otp"><summary>On this page</summary><ol>{jump}</ol></details>' if len(h2s) >= 5 else ""
    title_h = html.escape(smart(c["title"]))
    end = (f'<aside class="end" aria-label="Who made this"><p>{html.escape(MANIFEST["who_made_this"])} '
           f'<a href="{MANIFEST["about_url"]}">Who made this \u2192</a></p>'
           '<p class="share" data-js>Know someone this would help? <button type="button" data-share>Share this page</button></p></aside>'
           + (about_author() + RELATED if slug == ORDER[-1] else "")
           if slug not in CRISIS else "")
    if CORE:
        return core_chapter(dict(slug=slug, c=c, m=m, body_html=body_html, src_html=src_html, nxt=nxt, end=end, mins=mins, h2s=h2s,
                                 title=title, desc=desc, url=url, graph=graph, links=links, title_h=title_h))
    chrome = ('<div class="prog" aria-hidden="true"><i></i></div>'
              f'<nav class="rail" aria-label="This chapter"><p class="r-loc">{loc_line(c)}</p><p class="r-t">{title_h}</p>'
              + (f'<ol>{jump}</ol>' if h2s else "") +
              '<button class="leave" type="button" data-leave>Leave</button></nav>'
              '<nav class="dock" aria-label="Quick actions">' + (f'<a class="dock-help" href="/longafter/find-help">Find help</a>' if slug == "when-weighing-stops" else '<button type="button" data-mode-toggle aria-pressed="false" data-js>Just the steps</button>') +
              f'<a href="{BASE}/contents">Contents</a><button class="leave" type="button" data-leave>Leave</button></nav>\n')
    body = (f'{chrome}<div class="sky"><div class="in"><p class="loc">{loc_line(c)}</p>{mv_strip(c)}'
            f'{chapter_no(c)}<h1 id="top">{title_h}</h1>' + (f'<p class="q">{html.escape(smart(m["question"]))}</p>' if m["question"] else "") +
            f'<p class="by">By <a href="{MANIFEST["about_url"]}">{MANIFEST["author"]}</a> \u00b7 Last reviewed <time datetime="{S.TODAY}">{S.TODAY_HUMAN}</time> \u00b7 <span style="white-space:nowrap">{mins} min read</span></p>'
            '<div class="hrow"><div class="tools" data-js><div class="mode" role="group" aria-label="How much to show">'
            '<button type="button" data-mode="full" aria-pressed="true">Full read</button><button type="button" data-mode="steps" aria-pressed="false">Just the steps</button></div>'
            f'<button class="disc" type="button" data-discreet aria-pressed="false">Discreet mode</button></div>{otp}</div></div></div>\n'
            f'<main id="text">{callnow}' + (f'<p class="findhelp"><a href="/longafter/find-help">Find help where you live</a></p>' if slug == "when-weighing-stops" else "") + f'<section class="short" aria-label="The short answer"><p class="lab">The short answer</p>'
            f'<p>{(inline(m["short"]))}</p></section>\n<p class="notice">{BOOK["notice_short"]} <a href="{BASE}/how-to-use-this-book">Full notice</a>.</p>\n<article>{v8_ini(body_html, False)}</article>{src_html}{nxt}{end}</main>')
    return frame(title=title, desc=desc, url=url, ld={"@context": "https://schema.org", "@graph": graph}, body=body, part=c["part"])


def v8_ini(html, quiet=False):
    """v8: the illuminated initial goes on the first body paragraph (the comp's opener paragraph), only when it opens on a letter."""
    if not V8 or quiet: return html
    mm = re.search(r"<p(?P<a>[^>]*)>(?P<t>.*?)</p>", html, re.S)
    if not mm or 'class=' in mm.group('a') or not re.match(r"[“‘\"]?[A-Za-z]", _plain_text(mm.group('t'))): return html
    return html[:mm.start()] + '<p class="ini"' + mm.group('a') + '>' + mm.group('t') + '</p>' + html[mm.end():]

SITUATIONS = [("A partner", "is-this-normal-in-my-relationship"), ("Someone new", "is-it-love-bombing-or-are-they-just-keen"),
              ("Family", "am-i-overreacting-about-my-family"), ("A friend", "is-my-friend-using-me"),
              ("A boss or group", "is-it-my-boss-or-the-whole-place"), ("Myself", "am-i-the-problem")]
TOOL_CHIPS = [("Dial", "the-gradient"), ("Aftermath check", "the-reference-sample"), ("Three explanations", "the-discipline-of-three-explanations"),
              ("Evidence ladder", "what-is-evidence"), ("Safe to find out?", "before-you-test-is-testing-safe"), ("One-sentence check", "the-naming-test"),
              ("Cost of refusing", "the-cost-of-no"), ("Dashcam", "am-i-the-one-doing-it"), ("Track record", "scoring-your-own-past-calls")]


def dial_html(cover=False):
    """Option D only: a drawn dial with the seven positions; tap a position to read it."""
    words = ["rude", "thoughtless", "inconsiderate", "unkind", "harmful", "controlling", "abusive"]
    import math
    cx = cy = 150; r = 120
    notches = ""; labels = ""
    for i, w in enumerate(words):
        a = math.radians(-210 + i * 40)   # sweep from lower left, over the top, to lower right
        x1, y1 = cx + (r - 14) * math.cos(a), cy + (r - 14) * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        xb, yb = cx + (r + 22) * math.cos(a), cy + (r + 22) * math.sin(a)
        notches += (f'<g class="nt" data-i="{i}" data-w="{w}" tabindex="0" role="button" aria-label="Position {i+1} of 7: {w}">'
                    f'<circle cx="{xb:.1f}" cy="{yb:.1f}" r="19" class="hit"/><line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="tk"/>'
                    f'<circle cx="{xb:.1f}" cy="{yb:.1f}" r="5" class="dot"/></g>')
    head = ('<div class="dialcover">' if cover else '<section class="sec dialsec" aria-labelledby="dl-h"><h2 id="dl-h">The dial</h2>'
            '<p class="lede">Seven positions for hurtful behaviour, from rude to abusive. Tap one.</p>')
    tail = '</div>' if cover else '</section>'
    return (head +
            f'<div class="dial"><svg viewBox="0 0 300 300" role="group" aria-label="The dial, seven positions" width="300" height="300">'
            f'<circle cx="150" cy="150" r="104" class="face"/><path d="M 150 150 L 150 62" class="needle" id="needle" style="transform-origin:150px 150px;transform:rotate(-120deg)"/>'
            f'<circle cx="150" cy="150" r="9" class="hub"/>{notches}</svg>'
            f'<p class="dial-word" id="dial-word" aria-live="polite">rude</p></div>'
            f'<p><a class="dial-go" href="{BASE}/the-gradient">Open the dial</a></p>'
            """<script>(function(){var n=document.getElementById("needle"),w=document.getElementById("dial-word");document.querySelectorAll(".dial .nt").forEach(function(g){function go(){var i=+g.dataset.i;n.style.transform="rotate("+(-120+i*40)+"deg)";w.textContent=g.dataset.w;document.querySelectorAll(".dial .nt").forEach(function(o){o.classList.toggle("on",o===g)})}g.addEventListener("click",go);g.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();go()}})})})();</script>""" + tail)


def situations_html():
    lis = "".join(f'<li><a href="{BASE}/what-are-you-trying-to-weigh#{a}">{html.escape(n)}</a></li>' for n, a in SITUATIONS)
    return (f'<section class="sec" aria-labelledby="sit-h"><h2 id="sit-h">What are you trying to weigh?</h2>'
            f'<p class="lede">Pick the person on your mind. Each one has three chapters, in order.</p><ul class="chips big">{lis}</ul></section>')


def kit_fan():
    """v8: the comp's card file. Three of the book's own tool cards (name, When, Ask yourself) filed behind one another; the top card links to the kit page.
    The two cards behind are decoration (aria-hidden) and draw their words from data attributes, so no second copy of the kit text sits in the page."""
    f = OUT / "field-card.html"
    if not f.exists():
        return ""
    h = f.read_text()
    cards = re.findall(r'<p class="kc"><strong><a href="([^"]*)">([^<]*)</a></strong><span class="when">(.*?)</span><span class="ask">(.*?)</span></p>', h, re.S)
    tab = re.search(r"<h3[^>]*>([^<]*)</h3>", h[h.find('id="the-nine-tools'):])
    if len(cards) < 3 or not tab:
        return ""
    esc = lambda x: html.escape(_plain_text(x), quote=True)
    (u1, n1, w1, a1), (u2, n2, w2, a2), (u3, n3, w3, a3) = cards[0], cards[1], cards[2]
    return (f'<div class="cf8"><a class="ic8" href="{u1}"><span class="hole" aria-hidden="true"></span><span class="ic-tab" data-t="{esc(tab.group(1))}"></span>'
            f'<span class="ic-name">{html.escape(n1)}</span><span class="ic-when">{w1}</span><span class="ic-ask">{a1}</span><span class="ic-open" data-t="{ST["card_open"]}"></span></a>'
            f'<div class="ic8 back b1" aria-hidden="true"><span class="bk-name">{html.escape(n2)}</span></div><div class="ic8 back b2" aria-hidden="true"><span class="bk-name">{html.escape(n3)}</span></div></div>')


def kit_dialog(lis):
    """v8: the dialog the kit card opens (the same nine chips as the list above it, the existing lede and the link to the kit page; no new book words)."""
    return (f'<dialog class="kitd" id="kitd" aria-labelledby="kitd-h"><form method="dialog"><button class="kd-x" type="submit">{ST["close"]}</button></form>'
            f'<h2 id="kitd-h">{ST["tools_h"]}</h2><p class="lede">{ST["tools_lede"]}</p><ul class="chips tags">{lis}</ul><p><a class="more" href="{BASE}/field-card">{ST["kit_page"]}</a></p></dialog>')


def tools_strip():
    lis = "".join(f'<li><a href="{BASE}/{s}">{html.escape(n)}</a></li>' for n, s in TOOL_CHIPS)
    return (f'<section class="sec" aria-labelledby="tl-h"><h2 id="tl-h">Nine tools to keep</h2>'
            f'<p class="lede">Each one is a moment and a question. They are all on one page, <a href="{BASE}/field-card">the kit</a>.</p>{kit_fan() if V8 else ""}<ul class="chips tags">{lis}</ul>{kit_dialog(lis) if V8 else ""}</section>')


def contents_list():
    out = ['<ol class="path">']
    for pid in [p["id"] for p in PLAN["parts"] if p["id"] not in NOT_MOVEMENTS]:
        p = PARTS[pid]
        out.append(f'<li id="part-{pid}" style="--pa:{SKY[pid][2]}"><h3 id="ph-{pid}"><small>MOVEMENT {ROMAN[pid]}</small>{html.escape(p["title"])}</h3>{mv_strip({"part": pid})}<ol>')
        for s in p["chapters"]:
            c = CH[s]
            out.append(f'<li><a href="{BASE}/{s}"><b>{html.escape(c["title"])}</b><span>{html.escape(smart(META[s].get("question") or META[s]["short"]))}</span></a></li>')
        out.append("</ol></li>")
    out.append("</ol>")
    return "\n".join(out)


def tools_list():
    return ('<ul class="where" id="toolbox-list">' + "".join(
        f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in (PARTS[TOOLS]["chapters"] if TOOLS else [])) + "</ul>")


def index_html():
    if CORE:
        return core_index()
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Weighing: Is It Manipulation or Ordinary Conflict?",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in (PARTS["start"]["chapters"] if "start" in PARTS else []))
    body = (f'<div class="sky"><div class="cover">'
            '<div class="cover-text">'
            '<h1>The Weighing</h1><p class="q">How to be right about people. A free book on telling manipulation from ordinary conflict, '
            'weighing the evidence, checking your own read, and trusting again.</p><p class="cta"><a href="#sit-h">Start here</a><a class="alt" href="#s-h">Search the book</a></p></div>' +
            (dial_html(cover=True) if SKIN == 'd' else f'<img src="{BASE}/cover.webp" srcset="{BASE}/cover-360.webp 360w, {BASE}/cover.webp 720w" sizes="(max-width:600px) 40vw, 170px" width="720" height="1073" alt="The Weighing by Shae Stovell, book cover" fetchpriority="high">') +
            '</div></div>\n<main id="text">'
            f'<p class="safe">In danger right now? Stop weighing and get safe. Call <a href="tel:911">911</a>, call or text <a href="tel:988">988</a> for the 988 Suicide &amp; Crisis Lifeline, or call the National Domestic Violence Hotline at <a href="tel:18007997233">1-800-799-7233</a> (or text START to 88788). <a href="{BASE}/when-weighing-stops">When weighing stops</a>. '
            'The <b>Leave</b> button at the top clears this page instantly.</p>'
            + (dial_html() if SKIN == 'd' else '') + situations_html() + tools_strip() +
            (f'<section class="sec" aria-labelledby="w-h"><h2 id="w-h">Before you start</h2><ul class="where">{start}</ul></section>' if start else "") +
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you\u2019d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="am i overreacting" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            '<p class="lede">Six movements, from why to weigh at all to trusting people again. Every chapter stands alone.</p>'
            f'{contents_list()}</section>'
            f'<section class="sec" id="toolbox" aria-labelledby="t-h"><h2 id="t-h">Toolbox</h2><p class="lede">Things to keep, print or screenshot.</p>{tools_list()}</section>'
            f'<section class="sec" id="who" aria-labelledby="who-h"><h2 id="who-h">About the author</h2>{about_author(heading=False)}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            + (f'<p class="lede">{ST["upd_v5"]}</p>' if V8 else '') +
            '<p class="lede">v4 \u00b7 21 November 2026. Every chapter got its own page, a contents page, links to the matching patterns in the '
            'Pattern Decoder, and new cover art. v3 \u00b7 1 September 2026. The list of other books was brought up to date. '
            'v2 \u00b7 5 August 2026. A leftover build note was removed.</p></section></main>')
    return frame(title="The Weighing: Is It Manipulation or Ordinary Conflict?", desc=BOOK["description"], url=URL,
                 ld={"@context": "https://schema.org", "@graph": graph}, body=body, part="start", og_type="book")


def simple(title, desc, url, inner, robots=None, part="start", ld=None):
    if CORE:
        return core_simple(title, desc, url, inner, robots, part, ld)
    body = (f'<div class="sky"><div class="in"><p class="loc"><a href="{BASE}">The Weighing</a></p><h1 id="top">{title}</h1></div></div>'
            f'<main id="text"><div class="wrap" style="padding-top:24px">{inner}</div></main>')
    return frame(title=f"{plain(title)} \u00b7 The Weighing", desc=desc, url=url, ld=ld, body=body, part=part, robots=robots)


def search_html():
    idx = [{"s": s, "t": CH[s]["title"], "q": META[s].get("question") or META[s]["short"],
            "k": " ".join([CH[s]["keyword"]] + CH[s]["keywords2"] + re.findall(r"^## (.+)$", META_BODY[s], re.M)),
            "a": META[s]["short"]} for s in ORDER]
    inner = (f'<form class="find" action="{BASE}/search" method="get" role="search" onsubmit="return false">'
             '<label class="skip" for="sq">Search the book</label><input id="sq" name="q" type="search" placeholder="Type it the way you\u2019d say it" autocomplete="off">'
             '<button type="button" id="sb">Search</button></form><p class="lede" style="color:var(--fg2)">Nothing you type is sent anywhere or saved.</p>'
             '<ul class="results" id="res" aria-live="polite"></ul>'
             + (f"<script>var I=[];" if CORE else f'<script>var I={json.dumps(idx)};') +
             "function n(s){return s.toLowerCase().replace(/[\u2019']/g,'').replace(/[^a-z0-9 ]+/g,' ')}"
             "function go(){var q=n(document.getElementById('sq').value).split(' ').filter(function(w){return w.length>2});var r=document.getElementById('res');r.innerHTML='';if(!q.length)return;"
             "var sc=I.map(function(x){var t=n(x.t),k=n(x.k+' '+x.q),a=n(x.a),s=0;q.forEach(function(w){if(t.indexOf(w)>-1)s+=5;if(k.indexOf(w)>-1)s+=3;if(a.indexOf(w)>-1)s+=1;});return [s,x]}).filter(function(p){return p[0]>0}).sort(function(a,b){return b[0]-a[0]}).slice(0,12);"
             f"if(!sc.length){{r.innerHTML='<li class=\"nomatch\">No match. Try other words, or see <a href=\"{BASE}/contents\">every chapter</a>.</li>';return}}"
             f"sc.forEach(function(p){{var x=p[1],li=document.createElement('li'),a=document.createElement('a');a.href='{BASE}/'+x.s;a.textContent=x.t;var sp=document.createElement('span');sp.textContent=x.q;a.appendChild(sp);li.appendChild(a);r.appendChild(li)}})}}"
             "document.getElementById('sb').onclick=go;document.getElementById('sq').oninput=go;"
             + ("function ld(){var u=new URLSearchParams(location.search).get('q');if(u){document.getElementById('sq').value=u;go()}}"
                f"fetch('{BASE}/f/search.json?v={ASSET_V}').then(function(r){{return r.json()}}).then(function(j){{I=j;ld()}})</script>" if CORE else
                "var u=new URLSearchParams(location.search).get('q');if(u){document.getElementById('sq').value=u;go()}</script>"))
    if CORE:
        (OUT / "f").mkdir(exist_ok=True)
        (OUT / "f" / "search.json").write_text(json.dumps(idx, ensure_ascii=False, separators=(",", ":")))
    return simple("Search", "Search The Weighing. Nothing you type leaves this page.", f"{URL}/search", inner, robots="noindex, follow")


def all_html():
    parts = []
    for s in ORDER:
        c, mm = CH[s], META[s]
        main, _ = split_sources(META_BODY[s])
        parts.append(f'<section id="{s}"><h2 style="font:400 2rem/1.15 var(--disp);color:#fff;margin:2.4em 0 .2em">{html.escape(c["title"])}</h2>' +
                     (f'<p class="q" style="color:var(--fg2)">{html.escape(smart(mm["question"]))}</p>' if mm.get("question") else "") +
                     f'<div class="short" style="margin:16px 0"><p class="lab">The short answer</p><p>{(inline(mm["short"]))}</p></div>'
                     f'<article>{safe_badge(md(main))}</article></section>')
    toc = "<ol>" + "".join(f'<li><a href="#{s}">{html.escape(CH[s]["title"])}</a></li>' for s in ORDER) + "</ol>"
    inner = ('<p class="lede">The whole book on one page, for reading offline or printing. Save this page to keep it on your device. '
             f'Each chapter also has its own page with sources.</p><details><summary>Contents</summary>{toc}</details>' + "".join(parts) + about_author())
    return simple("The whole book on one page", "The Weighing, every chapter on one page.", f"{URL}/all", inner, robots="noindex, follow")


def contents_html():
    n = len([s for s in ORDER if CH[s]["part"] not in NOT_MOVEMENTS])
    inner = (f'<p class="lede">Every chapter of The Weighing, by movement. {n} chapters, free to read.</p>'
             f'<h2 id="the-six-movements" style="font:400 1.6rem/1.2 var(--disp);color:#fff">The six movements</h2>{contents_core(True) if CORE else contents_list()}'
             f'<h2 id="toolbox">Toolbox</h2>{tools_list()}<p class="notice" style="margin-top:28px">{BOOK["notice_short"]} <a href="{BASE}/how-to-use-this-book">Full notice</a>. <a href="{BASE}/limits">What this book can\u2019t do</a>.</p>' + about_author())
    graph = [{"@type": "CollectionPage", "@id": URL + "/contents", "url": URL + "/contents", "name": "The Weighing: Every Chapter",
              "isPartOf": {"@id": URL + "#book"}, "inLanguage": "en", "dateModified": S.TODAY,
              "mainEntity": {"@type": "ItemList", "numberOfItems": len(ORDER), "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": f"{URL}/{s}", "name": CH[s]["title"]} for i, s in enumerate(ORDER)]}},
             S.crumbs_ld([("Noble Father Creations", S.DOMAIN + "/"), ("The Weighing", URL), ("Every chapter", URL + "/contents")]),
             S.book_node(BOOK), S.PERSON, S.ORG]
    return simple("Every chapter, by movement", "Every chapter of The Weighing, a free book on how to be right about people, by movement.",
                  URL + "/contents", inner, ld={"@context": "https://schema.org", "@graph": graph})


def redirect_html(to):
    u = f"{URL}/{to}"
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex, follow">'
            f'<link rel="canonical" href="{u}"><meta http-equiv="refresh" content="0; url={BASE}/{to}"></head>'
            f'<body><p>This page has moved: <a href="{BASE}/{to}">{BASE}/{to}</a></p></body></html>\n')


META, META_BODY = {}, {}


def share_card():
    n = sum(1 for c in PLAN["chapters"] if c["part"] not in NOT_MOVEMENTS)
    card = {"slug": "scale", "title": "The Weighing", "fonts": ["fraunces"],
            "theme": {"bg": "#16140F", "fg": "#E7DFCE", "fg2": "#A09683", "panel": "#1D1A14", "glow": "#3A342A", "acc": "#C29A52",
                      "disp": "'fraunces',Georgia,serif", "body": "'fraunces',Georgia,serif"}}
    S.make_og(card, OUT, f"Free to read \u00b7 {n} chapters", "How to be right about people.")


def llms_txt():
    """A plain map of the book for AI assistants (llmstxt.org format): every page with its one-line answer."""
    out = [f"# {BOOK['title']}", "", f"> {BOOK['description']} By {MANIFEST['author']} ({S.DOMAIN}{MANIFEST['about_url']}). "
           "Free to read, no account, nothing stored. A thinking tool, not a diagnosis, legal or therapeutic advice.", "",
           f"The whole book on one page: {URL}/all", f"Every chapter: {URL}/contents", ""]
    for p in PLAN["parts"]:
        name = p["title"] if p["id"] in NOT_MOVEMENTS else f"Movement {ROMAN[p['id']]}: {p['title']}"
        out.append(f"## {name}")
        out += [f"- [{CH[s]['title']}]({URL}/{s}): {plain(inline(META[s]['short']))}" for s in p["chapters"]]
        out.append("")
    out += ["## Related", f"- [The Pattern Decoder]({S.DOMAIN}/playbook): the named tactics this book links to",
            f"- [The Long After]({S.DOMAIN}/longafter): life after leaving an abusive relationship",
            f"- [All books]({S.DOMAIN}/llms.txt)", ""]
    return "\n".join(out)


# ================================================================ v7 core: THE GAUGE PLATE (SKIN=core), design/scale-v7/
# Every interface string the core adds lives in STRINGS (one place to edit or translate). Book text is never touched here.
STRINGS = {
    "skip": "Skip to the text",
    "rail_label": "Main", "f_more": "More places", "r_theme": "Night", "r_contents": "Contents", "r_tools": "Tools", "r_back": "Back", "r_help": "Find help", "r_leave": "Leave",
    "leave_aria": "Leave this page now", "close": "Close", "resize": "Resize this panel",
    "contents_h": "Contents", "in_chapter": "In this chapter", "movements": "The six movements", "n_chapters": "{n} chapters",
    "every_chapter": "Every chapter, by movement", "search_book": "Search the book", "cover": "The Weighing, cover",
    "tools_h": "Worksheets you can use", "tools_lede": "Nine short exercises for your own situation. Each one is a moment and a question.", "kit_page": "All nine on one page: the kit",
    "set_btn": "Display", "set_h": "Display", "theme": "Theme", "t_auto": "Phone setting", "t_paper": "Paper", "t_night": "Night",
    "size": "Text size", "smaller": "A\u2212, smaller text", "larger": "A+, larger text", "spacing": "Spacing", "sp_tight": "Tight", "sp_normal": "Normal", "sp_roomy": "Roomy",
    "reading": "Reading", "full_read": "Full read", "just_steps": "Just the steps", "contrast": "More contrast", "discreet": "Discreet look",
    "set_note": "These settings live in the address of this page. Nothing is saved on your device.",
    "kb_btn": "Keyboard help", "kb_h": "Keyboard help",
    "kb": ["Tab and Shift+Tab move between controls.", "Enter or Space presses a button or opens a panel.",
           "On the dial, the arrow keys move one position; Home and End go to the first and last.",
           "Esc closes a panel.", "Esc twice, quickly, leaves this page at once."],
    "dial_h": "The dial", "dial_label": "Hurtful behaviour, from rude to abusive",
    "dial_pos": "Position {i} of 7: {w}", "dial_table": "Show as a table", "dial_open": "Open the dial",
    "dial_col1": "Position", "dial_col2": "Name",
    "when": "When", "ask": "Ask yourself", "copy": "Copy this card", "copied": "Copied", "copy_status": "Card copied. Nothing was saved.", "copy_fail": "Could not copy. Select the text instead.",
    "weighs": "This page weighs {kb} KB", "colo_h": "How this page was made",
    "colo_size": "This page", "colo_shared": "Style and script (shared, kept for the next page)", "colo_inline": "inside this page", "colo_fonts": "Fonts", "colo_hosts": "Hosts contacted", "colo_store": "Data stored on your device",
    "colo_none": "none", "colo_hosts_v": "none",
    "colo_built": "Generated at build", "colo_reload": "Everything here resets when you reload the page.",
    "find_help_bar": "Find help", "gate_on": "You ticked a line. Don\u2019t test. Read the box below.",
    "safe": "In danger right now? Stop weighing and get safe. Call <a href=\"tel:911\">911</a>, call or text <a href=\"tel:988\">988</a> for the 988 Suicide &amp; Crisis Lifeline, or call the National Domestic Violence Hotline at <a href=\"tel:18007997233\">1-800-799-7233</a> (or text START to 88788). <a href=\"{u}\">When weighing stops</a>. The <b>Leave</b> button at the bottom of the screen clears this page instantly.",
    "movement_of": "Movement {n} of {t}", "chapter_of": "chapter {c} of {t}",
    # part 2: the lens slip (the only new interface words; every slip's two sentences are the book's own)
    "upd_v5": "v5 · 1 December 2026. A new look: heavier type on a paper or night ground, a cover under tissue that you can lift, a mask on the quiz lines that you lift away to read the plain version, a plate for each movement, and larger print everywhere. The words of the book did not change.",
    "sc_entry": "Entry", "sc_of": "of 7", "sc_run": "The gradient", "sc_claim": "Claim", "sc_ev": "Evidence",
    "card_open": "Open the kit",
    "credits": "Movement plates: details of Albrecht D\u00fcrer, Melencolia I (1514), and Nicolaes de Bruyn, Frames for Mirrors (about 1600), both The Metropolitan Museum of Art, CC0. Paper: the blank margin of a sheet printed by Master ES, 1466 to 1467. Set in Ultra, Crimson Pro and UnifrakturMaguntia.",
    "lens_h": "Read the line", "lens_hint": "Drag the mask, or use the arrow keys.", "lens_unmask": "Show the mask",
    "lens_grip": "Lift the mask: how much of the plain meaning to show", "lens_vt0": "Showing what was said", "lens_vt1": "Showing what it says", "lens_vtn": "{n} percent lifted",
    "lens_fig": "A faceless man in a black fedora; a cracked porcelain mask is coming away from his face.",
    "to_night": "Switch to Night", "to_paper": "Switch to Paper",
    "lift": "Lift the tissue", "lower": "Lower the tissue",
    "lens_label": "Lens", "lens_said": "The line as said", "lens_plain": "The plain version", "lens_mid": "Part of each", "lens_both": "Show both",
    # the six movement blurbs printed under each movement opener: existing wording, taken verbatim from content/scale-v2/plan.json (check-core.mjs compares them)
    "movement_blurbs": [p["blurb"] for p in PLAN["parts"] if p["id"] not in NOT_MOVEMENTS],
}
ST = STRINGS
QUIET = {c["slug"] for c in PLAN["chapters"] if c.get("heavy")} | CRISIS
POS = ["rude", "thoughtless", "inconsiderate", "unkind", "harmful", "controlling", "abusive"]
KB_MARK = "⁣KB⁣"   # replaced by the measured size once the page is complete
NEXT_NOQUIET = lambda s: s and s not in QUIET and s not in CRISIS


def _min_css(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    t = re.sub(r"\s*\n\s*", "", t)
    t = re.sub(r"\s*([{};,>])\s*", r"\1", t)
    return re.sub(r";}", "}", t)


def _min_js(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return "\n".join(l.strip() for l in t.splitlines() if l.strip())


def _min_house(t):
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return "\n".join(l.strip() for l in t.splitlines() if l.strip() and not l.strip().startswith("//"))


def _fonts_core():
    """Literata (reading, optical size axis) and Bricolage Grotesque (display, interface): self-hosted, one roman file each, size-adjusted fallbacks.
    Fallback numbers: average advance width of Literata / Bricolage over a page of the book's own text against the system face; ascent and descent from the hhea tables."""
    f = BASE + "/f"
    return (f"@font-face{{font-family:Literata;font-weight:400 700;font-style:normal;font-display:swap;src:url({f}/literata-roman-400-700.woff2) format('woff2')}}"
            f"@font-face{{font-family:Bricolage;font-weight:500 800;font-style:normal;font-display:swap;src:url({f}/bricolage-500-800.woff2) format('woff2')}}"
            "@font-face{font-family:LF-g;src:local(Georgia);size-adjust:101%;ascent-override:116.5%;descent-override:30.5%;line-gap-override:0%}"
            "@font-face{font-family:LF-t;src:local('Times New Roman'),local('Liberation Serif'),local(Times);size-adjust:118.7%;ascent-override:99.2%;descent-override:25.9%;line-gap-override:0%}"
            "@font-face{font-family:BF;src:local(Arial),local('Liberation Sans'),local(Helvetica);size-adjust:99%;ascent-override:93.9%;descent-override:27.3%;line-gap-override:0%}")


CORE_DIR = ROOT / "design/scale-v7"
IC = {"back": '<path d="M19 12H5M12 19l-7-7 7-7"/>',
      "contents": '<path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01"/>',
      "tools": '<path d="M12.6 2.6a2 2 0 0 0-1.4-.6H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><circle cx="7.5" cy="7.5" r="1"/>',
      "help": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="4"/><path d="m4.9 4.9 4.3 4.3M14.8 14.8l4.3 4.3M14.8 9.2l4.3-4.3M4.9 19.1l4.3-4.3"/>',
      "leave": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>',
      "x": '<path d="M18 6 6 18M6 6l12 12"/>',
      "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
      "sliders": '<path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6"/>'}


def _ic(n):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{IC[n]}</svg>'


def _grain():
    """One pre-rendered 64x64 grain tile, 2-bit palette PNG (about 1 KB), about 3.5 percent specks: the theme sets how much of it shows."""
    import base64, io, random
    from PIL import Image
    r = random.Random(7)
    im = Image.new("P", (64, 64))
    im.putpalette([0, 0, 0, 0, 0, 0, 255, 255, 255, 255, 255, 255])
    im.putdata([r.choice((0, 0, 1, 2, 2, 3)) for _ in range(64 * 64)])
    b = io.BytesIO()
    im.save(b, "PNG", optimize=True, transparency=bytes([0, 9, 9, 0]), bits=2)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def strip_core(c):
    """Orientation only: six segments, the current movement marked, no fills, no percentages."""
    ids = [x["id"] for x in PLAN["parts"] if x["id"] not in NOT_MOVEMENTS]
    if c["part"] not in ids:
        return ""
    n = ids.index(c["part"]) + 1
    segs = "".join(f'<i{" class=now" if i == n else ""}></i>' for i in range(1, len(ids) + 1))
    return f'<span class="mv" role="img" aria-label="{ST["movement_of"].format(n=n, t=len(ids))}">{segs}</span>'


def loc_core(c):
    if c["part"] == "start":
        return f'<a href="{BASE}">Start here</a>'
    if c["part"] in ("tools", "appendix"):
        return f'<a href="{BASE}#toolbox">Toolbox</a>'
    ids = [x["id"] for x in PLAN["parts"] if x["id"] not in NOT_MOVEMENTS]
    p = PARTS[c["part"]]
    n = p["chapters"].index(c["slug"]) + 1
    return (f'<a href="{BASE}/contents#part-{c["part"]}">{ST["movement_of"].format(n=ids.index(c["part"]) + 1, t=len(ids))}</a>'
            f' · {ST["chapter_of"].format(c=n, t=len(p["chapters"]))}')


def chapter_no_core(c):
    if c["part"] in NOT_MOVEMENTS:
        return ""
    return f'<span class="o-num" aria-hidden="true">{PARTS[c["part"]]["chapters"].index(c["slug"]) + 1}</span>'


def ui_json():
    """Everything the sheets are made of, handed to core.js as data (the sheets are built in the browser, so no page carries them: about 7 KB saved per page)."""
    keys = ("resize", "close", "contents_h", "in_chapter", "movements", "every_chapter", "search_book", "cover", "tools_h", "tools_lede", "kit_page", "set_h", "theme", "t_auto", "t_paper",
            "t_night", "size", "smaller", "larger", "spacing", "sp_tight", "sp_normal", "sp_roomy", "reading", "full_read", "just_steps", "contrast", "discreet", "set_note", "kb_h", "kb")
    ids = [x["id"] for x in PLAN["parts"] if x["id"] not in NOT_MOVEMENTS]
    u = {k: ST[k] for k in keys}
    u.update(base=BASE, xicon=_ic("x"),
             mv=[[pid, html.escape(PARTS[pid]["title"]), ST["n_chapters"].format(n=len(PARTS[pid]["chapters"]))] for pid in ids],
             tools=[[html.escape(n), f"{BASE}/{sl}"] for n, sl in TOOL_CHIPS])
    return u


def rail_html(kind, quiet):
    """v5.3: three or four targets, each says what it is. Back (not on the cover), Contents (chapters and the worksheets), Find help, Leave."""
    back = ("back", ST["r_back"], f'<a class="rb back" href="{BASE}/contents" data-back>')
    cont = ("contents", ST["r_contents"], f'<a class="rb" href="{BASE}/contents" data-sheet="sh-contents">')
    help_ = ("help", ST["r_help"], f'<a class="rb help" href="{BASE}/when-weighing-stops">')
    leave = ("leave", ST["r_leave"], f'<a class="rb leave" href="about:blank" data-leave aria-label="{ST["leave_aria"]}">')
    items = [help_, cont, leave] if quiet else ([cont, help_, leave] if kind == "index" else [back, cont, help_, leave])
    return (f'<nav class="rail" aria-label="{ST["rail_label"]}">' + "".join(f'{o}{_ic(k)}<span>{html.escape(t)}</span></a>' for k, t, o in items) + "</nav>")


def footer_core(inline=False, home=False):
    mark = f'<img class="mark" src="{BASE}/f/brand-mark.webp" alt="" width="88" height="88" loading="lazy" decoding="async">' if (V8 and home) else ""
    cred = f'<p class="credits">{ST["credits"]}</p>' if (V8 and home) else ""
    return (f'<footer><div class="wrap">{mark}<p>{S.LICENSE_LINE}</p>{cred}<p>{BOOK["notice_short"]} <a href="{BASE}/limits">What this book can’t do</a>.</p><p class="help">{S.HELP_LINE}</p>'
            f'<nav aria-label="More"><a href="{BASE}/contents">Every chapter</a><a href="{BASE}/search">Search</a><a href="{MANIFEST["about_url"]}">Who made this</a></nav>'
            f'<details class="fmore"><summary>{ST["f_more"]}</summary><nav aria-label="{ST["f_more"]}"><a href="{BASE}">The Weighing, home</a><a href="{BASE}/all">The whole book on one page</a><a href="{BASE}/sources">Sources</a>'
            f'<a href="/playbook">The Pattern Decoder</a><a href="/topics">All topics</a><a href="/">Noble Father Creations</a></nav></details>'
            f'<p class="fbtn" data-js><button type="button" data-sheet="sh-set">{ST["set_btn"]}</button><button type="button" data-sheet="sh-kb">{ST["kb_btn"]}</button></p>'
            f'<details class="colo"><summary>{ST["weighs"].format(kb=KB_MARK)}</summary><div class="receipt"><h2>{ST["colo_h"]}</h2><dl>'
            f'<dt>{ST["colo_size"]}</dt><dd>{KB_MARK} KB</dd><dt>{ST["colo_shared"]}</dt><dd>{ST["colo_inline"] if inline else str(SHARED_KB) + " KB"}</dd><dt>{ST["colo_fonts"]}</dt><dd>{("Ultra, Crimson Pro, UnifrakturMaguntia " + str(FONT_KB_V8) + " KB") if V8 else "Literata " + str(FONT_KB["literata-roman-400-700.woff2"]) + " KB, Bricolage Grotesque " + str(FONT_KB["bricolage-500-800.woff2"]) + " KB"}</dd>'
            f'<dt>{ST["colo_hosts"]}</dt><dd>{ST["colo_hosts_v"]}</dd><dt>{ST["colo_store"]}</dt><dd>{ST["colo_none"]}</dd>'
            f'<dt>{ST["colo_built"]}</dt><dd>{S.TODAY}</dd></dl><p>{ST["colo_reload"]}</p></div></details></div></footer>')


FONT_KB_V8 = round(sum((ROOT / "design/scale-v8/fonts" / f).stat().st_size for f in ("ultra-latin-400-normal.woff2", "crimson-pro-latin-wght-normal.woff2", "crimson-pro-latin-wght-italic.woff2", "unifrakturmaguntia-latin-400-normal.woff2")) / 1024)
FONT_KB = {f: round((ROOT / "tools/fonts/web-scale" / f).stat().st_size / 1024) for f in ("literata-roman-400-700.woff2", "bricolage-500-800.woff2")}


def core_doc(*, title, desc, url, ld, main, part, kind, quiet=False, robots=None, og_type="article", c=None, h2s=(), nxt=None, inline=False, stub=None):
    hc, hh, hj, beacon = HOUSE
    head = S.head_tags(BOOK, title, desc, url, f"{URL}/og.png", "The Weighing by Shae Stovell, free to read", og_type)
    if robots:
        head = re.sub(r'<meta name="robots"[^>]*>', f'<meta name="robots" content="{robots}">', head)
    over = "@view-transition{navigation:none}" if quiet else ""
    pre = "".join(f'<link rel="preload" href="{BASE}/f/{f}" as="font" type="font/woff2" crossorigin>\n' for f in (("ultra-latin-400-normal.woff2", "crimson-pro-latin-wght-normal.woff2") if V8 else ("literata-roman-400-700.woff2", "bricolage-500-800.woff2")))
    prefetch = f'<link rel="prefetch" href="{BASE}/{nxt}">\n' if (nxt and NEXT_NOQUIET(nxt) and not quiet) else ""
    page = ("<!DOCTYPE html>\n<html lang=\"en\"" + (f' data-next="{BASE}/{stub}"' if stub else "") + ">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n" + head +
            (f'<meta name="theme-color" content="{"#E9DEC6" if V8 else "#edf0f2"}" media="(prefers-color-scheme: light)">\n<meta name="theme-color" content="{"#1B1714" if V8 else "#111214"}" media="(prefers-color-scheme: dark)">\n')
            + pre + prefetch + "<script>" + _min_js(HEAD_JS) + "</script>\n" + (("<script>" + _min_js(HEAD_STUB_JS) + "</script>\n") if stub else "")
            + _min_house(hc) + "\n"
            f"<style>{_fonts_core()}{CSS_MIN if inline else ''}</style>\n"
            + ("" if inline else f'<link rel="stylesheet" href="{BASE}/f/core.css?v={ASSET_V}">\n')
            + (f"<style>{over}</style>\n" if over else "")
            + (f'<script type="application/ld+json">{S.ld_json(ld)}</script>\n' if ld else "") + "</head>\n"
            f'<body data-page="{kind}"{" data-quiet" if quiet else ""}{(" data-part=" + c["part"]) if c and c["part"] not in NOT_MOVEMENTS else ""}>\n<div id="pg"><a class="skip" href="#text">{ST["skip"]}</a>\n'
            + (V8_DEFS if (V8 and kind != "cover" and not quiet) else "") + (V8_STAMP if (V8 and 'class="lens8"' in main and not quiet) else "") + main + "\n" + footer_core(inline, kind == "cover") + "</div>\n"
            + "\n"
            + rail_html(kind, quiet) + "\n" + hh.replace('aria-label="Open the Catalogue \u2014 Noble Father Creations"', 'aria-label="NF: open the Catalogue of Noble Father Creations"') + "\n" + _min_house(hj) + "\n" + (f"<script>{JS_MIN}</script>" if inline else f'<script defer src="{BASE}/f/core.js?v={ASSET_V}"></script>') + (f'<script defer src="{BASE}/f/opener.js?v={ASSET_V}"></script>' if (V8 and kind in ("chapter", "kit") and not quiet) else "") + (f'<script defer src="{BASE}/f/lens.js?v={ASSET_V}"></script>' if (V8 and 'class="lens8"' in main) else "") + (f'<script defer src="{BASE}/f/themer.js?v={ASSET_V}"></script>' if (V8 and not quiet) else "") + "\n" + beacon + "\n</body>\n</html>\n")
    # the page weighs what it weighs: measure, write the number in, and settle (a digit more or less changes the size by a byte)
    kb = 0
    for _ in range(4):
        out = page.replace(KB_MARK, str(kb))
        n = int(len(out.encode()) / 1024 + 0.5)
        if n == kb:
            break
        kb = n
    return out


def _doc_a11y(body):
    return a11y(body)


def core_opener(c, title_h, q, mins):
    return (f'<header class="opener"><p class="o-loc">{loc_core(c)}</p><div class="o-row">{strip_core(c)}<p class="o-set" data-js><button type="button" data-sheet="sh-set">{_ic("sliders")}<span>{ST["set_btn"]}</span></button></p></div>'
            f'{chapter_no_core(c)}' + (f'<div class="imp"><h1 class="o-title" id="top">{title_h}</h1><div class="stick" aria-hidden="true" data-t="{html.escape(_plain_text(title_h), quote=True)}"><span class="stick-type"></span><span class="stick-ink"></span></div><span class="roller" aria-hidden="true"></span><span class="platen" aria-hidden="true"></span></div>' if (V8 and c["slug"] not in QUIET and c["slug"] not in CRISIS) else f'<h1 class="o-title" id="top">{title_h}</h1>') + (f'<p class="q">{html.escape(smart(q))}</p>' if q else "") +
            f'<p class="by">By <a href="{MANIFEST["about_url"]}">{MANIFEST["author"]}</a> · Last reviewed <time datetime="{S.TODAY}">{TODAY_UK}</time><span class="dot"> · </span><span class="nw">{mins} min read</span></p></header>')


def core_chapter(d):
    slug, c, m = d["slug"], d["c"], d["m"]
    quiet = slug in QUIET
    crisis = slug in TEL_PAGES
    bar = ""
    if crisis:
        bar = f'<p class="findhelp"><a href="/longafter/find-help">Find help where you live</a></p>'
    elif quiet:
        bar = f'<p class="findhelp"><a href="{BASE}/when-weighing-stops">{ST["find_help_bar"]}</a></p>'
    pw = f'<main id="text" class="cw">{bar}' + core_opener(c, d["title_h"], m["question"], d["mins"]) + (
        f'<section class="short" aria-label="The short answer"><p class="lab">The short answer</p><p>{inline(m["short"])}</p></section>\n'
        f'<p class="notice">{BOOK["notice_short"]} <a href="{BASE}/how-to-use-this-book">Full notice</a>.</p>\n<article>{v8_ini(core_moments(slug, d["body_html"]), quiet)}</article>{d["src_html"]}{d["nxt"]}{d["end"]}</main>')
    kind = "crisis" if crisis else ("quiet" if quiet else ("kit" if slug == "field-card" else "chapter"))
    nx = ORDER[ORDER.index(slug) + 1] if ORDER.index(slug) + 1 < len(ORDER) else None
    return core_doc(title=d["title"], desc=d["desc"], url=d["url"], ld={"@context": "https://schema.org", "@graph": d["graph"]},
                    main=_doc_a11y(pw), part=c["part"], kind=kind, quiet=quiet, c=c, h2s=d["h2s"], nxt=nx, stub=(nx if nx and not quiet and nx not in QUIET else None))


def core_simple(title, desc, url, inner, robots, part, ld):
    inner = re.sub(r' style="[^"]*"', "", inner)
    body = (f'<main id="text" class="cw"><header class="opener"><p class="o-loc"><a href="{BASE}">The Weighing</a></p>'
            f'<div class="o-row"><p class="o-set" data-js><button type="button" data-sheet="sh-set">{_ic("sliders")}<span>{ST["set_btn"]}</span></button></p></div>'
            f'<h1 class="o-title" id="top">{title}</h1></header><div class="wrap">{inner}</div></main>')
    return core_doc(title=f"{plain(title)} · The Weighing", desc=desc, url=url, ld=ld, main=_doc_a11y(body), part=part, kind="simple", robots=robots)


DIAL = dict(px=150, py=163, r=135, a0=140, step=100 / 6, w=300, h=106)   # geometry shared with core.js (A0, STEP, PY, R)


def dial_core():
    import math
    D = DIAL
    pts = [(D["px"] + D["r"] * math.cos(math.radians(D["a0"] - D["step"] * i)), D["py"] - D["r"] * math.sin(math.radians(D["a0"] - D["step"] * i))) for i in range(7)]
    segs = "".join(f'<path d="M{pts[i][0]:.1f} {pts[i][1]:.1f}A{D["r"]} {D["r"]} 0 0 1 {pts[i+1][0]:.1f} {pts[i+1][1]:.1f}" stroke="var(--r{i+1})"/>' for i in range(6))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="var(--r{i+1})"/>' for i, (x, y) in enumerate(pts))
    x0, y0 = pts[0]
    rows = "".join(f'<tr><td>{i+1}</td><td>{w}</td></tr>' for i, w in enumerate(POS))
    return (f'<section class="dial" id="dial" aria-labelledby="dl-h"><div class="bezel"><div class="face">'
            f'<h2 class="dl-h" id="dl-h">{ST["dial_h"]}</h2><p class="dl-read" aria-hidden="true"><span>{POS[0]}</span></p>'
            f'<div class="stage"><svg viewBox="0 0 {D["w"]} {D["h"]}" aria-hidden="true" focusable="false"><g class="arc" fill="none" stroke-width="7" stroke-linecap="butt">{segs}</g>{dots}'
            f'<line class="needle" x1="{D["px"]}" y1="{D["py"]}" x2="{x0:.1f}" y2="{y0:.1f}"/></svg>'
            f'<div class="handle" role="slider" tabindex="0" aria-label="{ST["dial_label"]}" aria-valuemin="1" aria-valuemax="7" aria-valuenow="1" '
            f'aria-valuetext="{ST["dial_pos"].format(i=1, w=POS[0])}" style="left:{x0/D["w"]*100:.2f}%;top:{y0/D["h"]*100:.2f}%"></div></div>'
            f'<p class="dl-ends"><span>{POS[0]}</span><span>{POS[-1]}</span></p>'
            f'<div class="dl-foot"><details class="dl-tbl"><summary>{ST["dial_table"]}</summary><table><thead><tr><th scope="col">{ST["dial_col1"]}</th><th scope="col">{ST["dial_col2"]}</th></tr></thead><tbody>{rows}</tbody></table></details>'
            f'<a class="dl-go" href="{BASE}/the-gradient">{ST["dial_open"]}</a></div></div></div></section>')


def interlude_strip(pid):
    ids = [x["id"] for x in PLAN["parts"] if x["id"] not in NOT_MOVEMENTS]
    n = ids.index(pid) + 1
    segs = "".join(f'<i{" class=now" if i == n else ""}></i>' for i in range(1, len(ids) + 1))
    return f'<span class="il-v" role="img" aria-label="{ST["movement_of"].format(n=n, t=len(ids))}">{segs}</span>'


def contents_core(open_all=False):
    """The six movement openers. Each is an interlude: a giant numeral (decorative, 'Movement N of 6' is read by the strip), the movement's own title and blurb
    (existing wording from plan.json), and a vertical strip that measures one thing: which of the six movements this is."""
    out = ['<ol class="path">']
    for i, pid in enumerate([p["id"] for p in PLAN["parts"] if p["id"] not in NOT_MOVEMENTS], 1):
        p = PARTS[pid]
        out.append(f'<li id="part-{pid}" class="interlude"><details{" open" if open_all else ""}><summary><span class="il-n" aria-hidden="true" data-n="{i}"></span><h3 id="ph-{pid}"><small>Movement {ROMAN[pid]}</small>{html.escape(p["title"])}</h3>'
                   f'<span class="cnt">{ST["n_chapters"].format(n=len(p["chapters"]))}</span>{interlude_strip(pid)}</summary><p class="il-b">{html.escape(p["blurb"])}</p><ol>')
        for s in p["chapters"]:
            out.append(f'<li><a href="{BASE}/{s}"><b>{html.escape(CH[s]["title"])}</b><span>{html.escape(smart(META[s].get("question") or META[s]["short"]))}</span></a></li>')
        out.append("</ol></details></li>")
    out.append("</ol>")
    if V8:
        out.append(f'<script defer src="{BASE}/f/tally.js?v={ASSET_V}"></script>')
    return "\n".join(out)


V8_DEFS = '<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute"><filter id="impressl" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale=".9"/></filter></svg>'


def v8_cover():
    """The approved tissue-guard cover (design/scale-v8/book/cover.html.src, extracted from comp-final by build-cover.py)."""
    s = (ROOT / "design/scale-v8/book/cover.html.src").read_text()
    s = s.replace("assets/comp/", BASE + "/f/")
    s = re.sub(r'class="cover"', 'class="cv8"', s, 1)
    s = s.replace('class="title"', 'class="ctitle"').replace('class="plate" aria-hidden="true"', 'class="cplate" role="img" aria-label="The Weighing by Shae Stovell, book cover: a lantern-lit balance between faces in masks"')
    s = re.sub(r'<div class="cta">.*?</div>', lambda m: f'<p class="cta"><a class="go" href="#sit-h">Begin</a><a class="alt" href="#contents">Contents</a></p><p class="o-set" data-js><button type="button" data-sheet="sh-set">{_ic("sliders")}<span>{ST["set_btn"]}</span></button></p>', s, 1, flags=re.S)
    s = re.sub(r'<p class="tagline">(.*?)</p>\s*<p class="lede">(.*?)</p>', r'<p class="lede q"><span class="tagline">\1</span> \2</p>', s, 1, flags=re.S)
    s = s.replace('<span>Lift the tissue</span>', f'<span>{ST["lift"]}</span>').replace('id="liftBtn"', f'id="liftBtn" data-up="{ST["lift"]}" data-dn="{ST["lower"]}"')
    defs = '<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute"><filter id="impressl" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale=".9"/></filter></svg>'
    return defs + s + f'<script defer src="{BASE}/f/cover.js?v={ASSET_V}"></script><script defer src="{BASE}/f/kitd.js?v={ASSET_V}"></script>'


def core_index():
    graph = [dict(S.book_node(BOOK, [CH[s] for s in ORDER]), **{"mainEntityOfPage": URL}),
             {"@type": "WebPage", "@id": URL, "url": URL, "name": "The Weighing: Is It Manipulation or Ordinary Conflict?",
              "description": BOOK["description"], "inLanguage": "en", "about": {"@id": URL + "#book"},
              "dateModified": S.TODAY, "isAccessibleForFree": True, "license": S.LICENSE_URL}, S.PERSON, S.ORG]
    start = "".join(f'<li><a href="{BASE}/{s}">{html.escape(CH[s]["title"])}</a></li>' for s in (PARTS["start"]["chapters"] if "start" in PARTS else []))
    top = ('<main id="text" class="cw cover-pg">' + v8_cover() + '<section class="cv" aria-label="Contents and help">'
             + dial_core() + f'<p class="safe">{ST["safe"].format(u=BASE + "/when-weighing-stops")}</p></section>'
             + f'<section class="lens-sec" id="lens" aria-labelledby="lens-h"><div class="lens-in"><h2 class="lens-h" id="lens-h">{ST["lens_h"]}</h2>'
             + lens8(html.escape(ST["lens_ex_said"], quote=False), html.escape(ST["lens_ex_says"], quote=False))
             + f'<p class="lens-src">From <a href="{BASE}/power-changes-the-meaning">{html.escape(CH["power-changes-the-meaning"]["title"])}</a>.</p></div></section>') if V8 else ('<main id="text" class="cw cover-pg"><section class="cv" aria-label="Title">'
            f'<figure class="plate"><img src="{BASE}/cover-360.webp" srcset="{BASE}/cover-360.webp 360w, {BASE}/cover.webp 720w" sizes="(max-width:600px) 100vw, 560px" width="720" height="1073" alt="The Weighing by Shae Stovell, book cover" fetchpriority="high"></figure>'
            f'<div class="cv-t"><h1>The Weighing</h1><p class="o-set" data-js><button type="button" data-sheet="sh-set">{_ic("sliders")}<span>{ST["set_btn"]}</span></button></p></div><p class="q">How to be right about people. A free book on telling manipulation from ordinary conflict, '
            'weighing the evidence, checking your own read, and trusting again.</p>' + dial_core() +
            '<p class="cta"><a class="go" href="#sit-h">Start here</a><a class="alt" href="#s-h">Search the book</a></p>'
            + f'<p class="safe">{ST["safe"].format(u=BASE + "/when-weighing-stops")}</p></section>')
    body = (top
            + situations_html() + tools_strip() +
            (f'<section class="sec" aria-labelledby="w-h"><h2 id="w-h">Before you start</h2><ul class="where">{start}</ul></section>' if start else "") +
            f'<section class="sec" aria-labelledby="s-h"><h2 id="s-h">Search</h2><p class="lede">Type it the way you’d say it. Nothing you type leaves this page.</p>'
            f'<form class="find" action="{BASE}/search" method="get" role="search"><label class="skip" for="q">Search the book</label>'
            '<input id="q" name="q" type="search" placeholder="am i overreacting" autocomplete="off"><button type="submit">Search</button></form></section>'
            f'<section class="sec" id="contents" aria-labelledby="c-h"><h2 id="c-h">Contents</h2>'
            '<p class="lede">Six movements, from why to weigh at all to trusting people again. Every chapter stands alone.</p>'
            f'{contents_core()}</section>'
            f'<section class="sec" id="toolbox" aria-labelledby="t-h"><h2 id="t-h">Toolbox</h2><p class="lede">Things to keep, print or screenshot.</p>{tools_list()}</section>'
            f'<section class="sec" id="who" aria-labelledby="who-h"><h2 id="who-h">About the author</h2>{about_author(heading=False)}</section>'
            '<section class="sec" id="updates" aria-labelledby="u-h"><h2 id="u-h">Updates</h2>'
            '<p class="lede"><b>v5.10 · 18 December 2026.</b> Removed all analytics. Nothing on this site counts visits any more, and no page loads anything from another company’s server.</p>'
            '<p class="lede"><b>v5.9 · 15 December 2026.</b> Corrected who named institutional betrayal and when: the psychologist Jennifer Freyd introduced the term in 2008, then set it out with Carly Parnitzke Smith in 2014.</p>'
            f'<p class="lede"><b>v5.8 · 14 December 2026.</b> Every web address on the <a href="{BASE}/sources">Sources</a> page and in each chapter’s sources is now a link, long addresses fit on a phone screen, and there is a new share picture for links.</p>'
            '<p class="lede"><b>v5.7 · 8 December 2026.</b> The researchers and writers behind the terms this book uses are now credited where each term is explained, in the A to Z, and in a new list of who coined what in How to use this book. A clearer privacy note and an email address for corrections. '
            'v5.6 · 6 December 2026. The chapters now read more like a friend talking you through the ideas, in plainer words and full sentences. The kit opens as a small sheet from the cover, and Movement V has its own opener. Every researcher the book names is now credited in a Sources list, including the originators of DARVO, the BITE model and concept creep. '
            'v5 · 1 December 2026. A new design for the whole book. '
            'v4 · 21 November 2026. Every chapter got its own page, a contents page, links to the matching patterns in the '
            'Pattern Decoder, and new cover art. v3 · 1 September 2026. The list of other books was brought up to date. '
            'v2 · 5 August 2026. A leftover build note was removed.</p></section></main>')
    return core_doc(title="The Weighing: Is It Manipulation or Ordinary Conflict?", desc=BOOK["description"], url=URL,
                    ld={"@context": "https://schema.org", "@graph": graph}, main=_doc_a11y(body), part="start", kind="cover", og_type="book", c=None, h2s=(), nxt=ORDER[0] if ORDER else None)



# ---------------------------------------------------------------- v7 core, part 2: the dealt moments and the interludes (design/scale-v7/slips.json, epigraphs.json)
import datetime as _dt
_d = _dt.date.today()
TODAY_UK = f"{_d.day} {_d.strftime('%B')} {_d.year}"   # British date order for the opener (the shared builder's TODAY_HUMAN is US order and stays untouched)
SLIPS = json.loads((CORE_DIR / "slips.json").read_text())["slips"]
if CORE:
    _ex = next(x for x in SLIPS if x["slug"] == "power-changes-the-meaning")
    ST["lens_ex_said"], ST["lens_ex_says"] = _ex["said"], _ex["says"]
    ST["lens_src"] = f'From {CH["power-changes-the-meaning"]["title"]}.'
EPIGRAPHS = json.loads((CORE_DIR / "epigraphs.json").read_text())["epigraphs"]
GRADIENT_SLUG = "the-gradient"
RECEIPTS_SLUG = "the-two-errors-and-what-they-actually-cost"


def _plain_text(h):
    return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()


V8_STAMP = '<svg width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute"><filter id="stampinks" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="9" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.9 1.55" result="holes"/><feComposite in="SourceGraphic" in2="holes" operator="in" result="pitted"/><feDisplacementMap in="pitted" in2="n" scale=".9"/></filter></svg>'


def lens8(said_html, says_html):
    """The comp's Lens: the owner's faceless figure, a porcelain mask that lifts away, the polite line on a slip pinned to the mask, the plain meaning stamped on his chest.
    The said and says texts are the book's own sentences (real elements, so the words stay in the page)."""
    rims = "".join(f'<div class="m-rim r{i}" aria-hidden="true"></div>' for i in range(6, 0, -1))
    return ('<div class="lens8"><div class="sh8"><div class="lens-stage"><div class="fig">'
            f'<div class="fig-plate" role="img" aria-label="{html.escape(ST["lens_fig"], quote=True)}"></div>'
            f'<p class="says"><span class="imp-ink">{says_html}</span></p><div class="m-shadow" aria-hidden="true"></div>'
            f'<div class="frisket">{rims}<div class="m-in" aria-hidden="true"></div><div class="m-face" aria-hidden="true"></div><div class="said"><p class="slipq">{said_html_wrap(said_html)}</p></div></div></div>'
            f'<div class="grip" role="slider" tabindex="0" aria-label="{html.escape(ST["lens_grip"], quote=True)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" aria-valuetext="{ST["lens_vt0"]}" '
            f'data-vt0="{ST["lens_vt0"]}" data-vt1="{ST["lens_vt1"]}" data-vtn="{ST["lens_vtn"]}"></div></div></div>'
            f'<div class="lens-foot"><p class="lens-read">{ST["lens_hint"]}</p><button type="button" class="l8-btn" data-both aria-pressed="false" data-on="{ST["lens_unmask"]}">{ST["lens_both"]}</button></div></div>')


def said_html_wrap(x):
    return x


def apply_slips(slug, body):
    """Wrap an existing quiz item (the quoted line, then the book's own plain translation) as a lens slip. No prose is added:
    slips.json holds the two strings exactly as printed, and the build fails if the pair is not found once, verbatim."""
    pat = re.compile(r"<li><details><summary>(.*?)</summary><p>(.*?)</p></details></li>", re.S)
    for n, sl in enumerate([x for x in SLIPS if x["slug"] == slug], 1):
        hits = [m for m in pat.finditer(body) if _plain_text(m.group(1)) == sl["said"] and _plain_text(m.group(2)) == sl["says"]]
        assert len(hits) == 1, f"lens slip not found verbatim exactly once in {slug}: {sl['said'][:60]}"
        m = hits[0]
        uid = f"lens-{n}"
        if V8:
            new = '<li class="slip-li">' + lens8(m.group(1), m.group(2)) + '</li>'
        else:
            new = (f'<li class="slip-li"><div class="slip" data-slip>' + ('<span class="slip-fig" aria-hidden="true"></span>' if V8 else '') + f'<p class="slip-said">{m.group(1)}</p>'
                           f'<div class="slip-ctl" data-js><label for="{uid}">{ST["lens_label"]}</label>'
                           f'<input id="{uid}" type="range" min="0" max="10" step="1" value="0" data-t0="{ST["lens_said"]}" data-t1="{ST["lens_plain"]}" data-tm="{ST["lens_mid"]}">'
                           f'<button type="button">{ST["lens_both"]}</button></div>'
                           f'<p class="slip-says">{m.group(2)}</p></div></li>')

        body = body[:m.start()] + new + body[m.end():]
    return body


def apply_epigraph(slug, body):
    for e in [x for x in EPIGRAPHS if x["slug"] == slug]:
        pat = re.compile(r'<div class="blk blk-pull">(.*?)</div>', re.S)
        hits = [m for m in pat.finditer(body) if _plain_text(m.group(1)).startswith(e["starts"])]
        assert len(hits) == 1, f"epigraph pull not found exactly once in {slug}: {e['starts'][:50]}"
        m = hits[0]
        body = body[:m.start()] + '<div class="blk blk-pull epi">' + m.group(1) + "</div>" + body[m.end():]
    return body


def apply_receipts(slug, body):
    if slug != RECEIPTS_SLUG:
        return body
    a = '<div class="blk blk-compare"><p class="blk-k">Two receipts</p>'
    assert body.count(a) == 1, "the two receipts block not found"
    return body.replace(a, '<div class="blk blk-compare rcpt"><p class="blk-k">Two receipts</p>')


def _scene_panel(labels):
    """The sticky panel of the gradient scene: the arc with its seven positions, a needle that turns with the scroll, and three bands named with the chapter's own three test words.
    Decorative (aria-hidden): every sentence it relates to stays in the chapter, in order."""
    import math
    D = DIAL
    pts = [(D["px"] + D["r"] * math.cos(math.radians(D["a0"] - D["step"] * i)), D["py"] - D["r"] * math.sin(math.radians(D["a0"] - D["step"] * i))) for i in range(7)]
    segs = "".join(f'<path d="M{pts[i][0]:.1f} {pts[i][1]:.1f}A{D["r"]} {D["r"]} 0 0 1 {pts[i+1][0]:.1f} {pts[i+1][1]:.1f}" stroke="var(--r{i+1})"/>' for i in range(6))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="var(--r{i+1})"/>' for i, (x, y) in enumerate(pts))
    x0, y0 = pts[0]
    bands = "".join(f'<li class="b{i+1}" data-t="{html.escape(t)}"></li>' for i, t in enumerate(labels))
    return (f'<div class="scene-panel" aria-hidden="true"><svg viewBox="0 0 {D["w"]} {D["h"]}" focusable="false"><g fill="none" stroke-width="7">{segs}</g>{dots}'
            f'<line class="sc-needle" x1="{D["px"]}" y1="{D["py"]}" x2="{x0:.1f}" y2="{y0:.1f}"/></svg><ol class="sc-bands">{bands}</ol></div>')


def v8_scene(body):
    """The comp's pinned balance, built from the chapter's own seven quiz pairs (decorative, aria-hidden). Every word shown is the book's own, drawn by CSS from data
    attributes so it is not a second copy in the page text. Position names and sentences come from the chapter in dial order."""
    pairs = re.findall(r"<li><details><summary>(.*?)</summary><p>(.*?)</p></details></li>", body, re.S)
    by = {}
    for said, says in pairs:
        w = re.match(r"\s*(?:(?:That|It)(?:\u2019s|'s| is) (?:an? )?)?([A-Za-z]+)", _plain_text(says))
        if w and w.group(1).lower() in POS and "notches" not in said and w.group(1).lower() not in by:
            by[w.group(1).lower()] = (_plain_text(said), _plain_text(says))
    assert len(by) == 7, f"gradient scene: expected 7 position answers, found {sorted(by)}"
    def verdict(says):
        sents = re.findall(r"[^.!?]+[.!?]", says)
        out = sents[0].strip()
        if len(out) <= 14 and len(sents) > 1 and len(sents[1].strip()) <= 60:
            out += " " + sents[1].strip()
        return out
    esc = lambda x: html.escape(x, quote=True)
    rows = "".join(f'<li><span class="g"><span class="lg-n" data-t="{esc(w)}"></span></span><span class="ink"><span class="lg-n" data-t="{esc(w)}"></span><span class="lg-e"><span class="lg-t" data-t="{esc(by[w][0])}"></span><span class="lg-v" data-t="{esc(verdict(by[w][1]))}"></span></span></span><span class="wipe"></span></li>' for w in POS)
    drum = "".join(f"<span>{i}</span>" for i in range(1, 8))
    svg = (ROOT / "design/scale-v8/book/scene.svg").read_text().replace("{F}", BASE + "/f")
    return ('<section class="scene8" id="gradient8" aria-hidden="true"><div class="sp8">'
            f'<div class="sc-head"><span class="ct8"><span class="ct-w" data-t="{ST["sc_entry"]}"></span><span class="drum"><span class="drum-strip">{drum}</span></span><span class="ct-w" data-t="{ST["sc_of"]}"></span></span><span class="sc-run" data-t="{ST["sc_run"]}"></span></div>'
            f'<div class="scale-wrap" id="scaleWrap8">{svg}</div><div class="now8"><span class="now8-t" id="nowT8"></span></div>'
            f'<div class="lwin" id="lwin8"><div class="lg-head"><span class="ct-w" data-t="{ST["sc_claim"]}"></span><span class="ct-w" data-t="{ST["sc_ev"]}"></span></div><div class="lg-view"><ol class="lg8" id="ledger8">{rows}</ol></div></div>'
            f'</div></section>'
            f'<script defer src="{BASE}/f/gsap.min.js?v={ASSET_V}"></script><script defer src="{BASE}/f/ScrollTrigger.min.js?v={ASSET_V}"></script><script defer src="{BASE}/f/scene.js?v={ASSET_V}"></script>')


def apply_scene(slug, body):
    """The gradient scene: wrap the chapter's own section 'The three tests that move a behaviour right' (heading, lead-in and the three tests) so a sticky panel can sit above it."""
    if slug != GRADIENT_SLUG:
        return body
    m = re.search(r'<h2 id="the-three-tests-that-move-a-behaviour-right">.*?(?=<div class="blk blk-tool">)', body, re.S)
    assert m, "gradient scene section not found"
    if V8:
        return body[:m.start()] + v8_scene(body) + body[m.start():]
    sec = m.group(0)
    labels = re.findall(r"<p><strong>(Freedom|Repetition|Response)\.</strong>", sec)
    assert len(labels) == 3, "the three test paragraphs were not found"
    sec = re.sub(r"<p>(<strong>(?:Freedom|Repetition|Response)\.</strong>)", r'<p class="sc-cap">\1', sec)
    return body[:m.start()] + '<section class="scene-pin" data-scene>' + _scene_panel(labels) + sec + "</section>" + body[m.end():]


def core_moments(slug, body):
    """At most one dealt moment per chapter, never in a quiet chapter (asserted here, and guarded in check-core.mjs)."""
    body = apply_slips(slug, body)
    body = apply_epigraph(slug, body)
    body = apply_receipts(slug, body)
    body = apply_scene(slug, body)
    n = len(re.findall(r'class="slip"|blk-pull epi|blk-compare rcpt|class="scene-pin"', body))
    assert n <= 1, f"{slug}: more than one dealt moment"
    assert n == 0 or slug not in QUIET, f"{slug}: a dealt moment in a quiet chapter"
    return body


def stub_tile(slug, kind, t):
    """The next-chapter tile. Only the first ('Next') tile becomes a torn stub, and only between two ordinary chapters:
    never into or out of a content-note chapter or the crisis page. It carries no done state, count or memory."""
    title = html.escape(CH[t]["title"])
    if kind != "Next" or slug in QUIET or t in QUIET:
        return f'<li><a href="{BASE}/{t}"><small>{kind}</small>{title}</a></li>'
    n = PARTS[CH[t]["part"]]["chapters"].index(t) + 1 if CH[t]["part"] not in NOT_MOVEMENTS else 0
    num = f'<span class="st-num" aria-hidden="true" data-n="{n}"></span>' if n else ""
    return (f'<li><a class="stub" href="{BASE}/{t}"><span class="st-top"><small>{kind}</small>{num}<span class="st-title">{title}</span></span>'
            f'<span class="st-cut" aria-hidden="true">{_ic("arrow")}</span></a></li>')

CORE_CSS = (CORE_DIR / "core.css").read_text() if CORE else ""
CORE_JS = ((CORE_DIR / "core.js").read_text().replace("#111214", "#1B1714" if V8 else "#111214").replace("#edf0f2", "#E9DEC6" if V8 else "#edf0f2").replace("__DIAL__", json.dumps(DIAL)).replace("__UI__", json.dumps(ui_json(), ensure_ascii=False)).replace("__STR__", json.dumps({k: ST[k] for k in ("copy", "copied", "copy_status", "copy_fail", "dial_pos", "gate_on")} | {"pos": POS}, ensure_ascii=False))) if CORE else ""
HEAD_JS = (CORE_DIR / "head.js").read_text().replace("#111214", "#1B1714" if V8 else "#111214").replace("#edf0f2", "#E9DEC6" if V8 else "#edf0f2") if CORE else ""
HEAD_STUB_JS = (CORE_DIR / "head-stub.js").read_text() if CORE else ""
_GRAIN = _grain() if CORE else ""
CSS_MIN = _min_css((CORE_CSS + (((ROOT / "design/scale-v8/book/v8.css").read_text() + (ROOT / "design/scale-v8/book/cover.css").read_text() + (ROOT / "design/scale-v8/book/scene.css").read_text() + (ROOT / "design/scale-v8/book/lens.css").read_text()) if V8 else "")).replace("GRAIN_URL", _GRAIN).replace("V8F/", BASE + "/f/")) if CORE else ""
JS_MIN = _min_js(CORE_JS) if CORE else ""
import hashlib as _hl
ASSET_V = _hl.sha1((CSS_MIN + JS_MIN).encode()).hexdigest()[:8]
SHARED_KB = round((len(CSS_MIN.encode()) + len(JS_MIN.encode())) / 1024)


def main():
    global HOUSE
    chs = parse()
    missing = [s for s in ORDER if s not in chs]
    assert not missing, f"unwritten pages: {missing}"
    for s in ORDER:
        META[s] = chs[s]["meta"]; META_BODY[s] = chs[s]["body"]
    HOUSE = house()
    keep = {"index.html", "contents.html", "search.html", "all.html", "sources.html"}
    for i, s in enumerate(ORDER, 1):
        S.write(OUT / f"{s}.html", page(s, chs[s], i))
        keep.add(f"{s}.html")
    for old, new in PLAN.get("old_redirects", {}).items():
        S.write(OUT / f"{old}.html", redirect_html(new)); keep.add(f"{old}.html")
    (OUT / "f").mkdir(exist_ok=True)
    if CORE:
        (OUT / "f" / "core.css").write_text(CSS_MIN)
        (OUT / "f" / "core.js").write_text(JS_MIN)
    if V8:
        for ff in ("ultra-latin-400-normal.woff2", "crimson-pro-latin-wght-normal.woff2", "crimson-pro-latin-wght-italic.woff2", "unifrakturmaguntia-latin-400-normal.woff2"):
            (OUT / "f" / ff).write_bytes((ROOT / "design/scale-v8/fonts" / ff).read_bytes())
        for tx in ("tex-paper.webp", "tex-paper-night.webp", "plate-base.webp", "layer-masks-left.webp", "layer-masks-right.webp", "layer-candle-glow.webp", "layer-scale-core.webp", "layer-heart-pan.webp", "layer-evidence-pan.webp", "glassine.webp"):
            (OUT / "f" / tx).write_bytes((ROOT / "design/scale-v8/assets/comp" / tx).read_bytes())
        (OUT / "f" / "brand-mark.webp").write_bytes((ROOT / "design/scale-v8/assets/comp/brand-mark.webp").read_bytes())
        for pl in (ROOT / "design/scale-v8/book/plates").glob("*.webp"):
            (OUT / "f" / pl.name).write_bytes(pl.read_bytes())
        for vf in ("gsap.min.js", "ScrollTrigger.min.js"):
            (OUT / "f" / vf).write_bytes((ROOT / "design/scale-v8/vendor" / vf).read_bytes())
        (OUT / "f" / "themer.js").write_text(_min_js((ROOT / "design/scale-v8/book/themer.js").read_text()))
        (OUT / "f" / "opener.js").write_text(_min_js((ROOT / "design/scale-v8/book/opener.js").read_text()))
        for src, dst in (("fig-bare-paper.webp", "lens-bare-paper.webp"), ("fig-bare-night.webp", "lens-bare-night.webp"), ("fig-mask-paper.webp", "lens-mask-paper.webp"), ("fig-mask-night.webp", "lens-mask-night.webp"), ("fig-mask-in.webp", "lens-mask-in.webp"), ("tex-obsidian.webp", "tex-obsidian.webp")):
            (OUT / "f" / dst).write_bytes((ROOT / "design/scale-v8/assets/comp" / src).read_bytes())
        (OUT / "f" / "lens.js").write_text(_min_js((ROOT / "design/scale-v8/book/lens.js").read_text()))
        (OUT / "f" / "tally.js").write_text(_min_js((ROOT / "design/scale-v8/book/tally.js").read_text()))
        (OUT / "f" / "scene.js").write_text(_min_js((ROOT / "design/scale-v8/book/scene.js").read_text()))
        for pn in ("pan-evidence.webp", "pan-heart-ash.webp", "pan-heart.webp"):
            (OUT / "f" / pn).write_bytes((ROOT / "design/scale-v8/assets/comp" / pn).read_bytes())
        (OUT / "f" / "cover.js").write_text(_min_js((ROOT / "design/scale-v8/book/cover.js").read_text()))
        (OUT / "f" / "kitd.js").write_text(_min_js((ROOT / "design/scale-v8/book/kitd.js").read_text()))
    for ff in (["literata-roman-400-700.woff2", "bricolage-500-800.woff2"] if CORE else FONT_FILES):
        (OUT / "f" / ff).write_bytes((ROOT / "tools/fonts/web-scale" / ff).read_bytes())
    S.write(OUT / "index.html", index_html())
    S.write(OUT / "contents.html", contents_html())
    S.write(OUT / "search.html", search_html())
    S.write(OUT / "all.html", all_html())
    S.write(OUT / "sources.html", sources_html())
    stale = [f.name for f in OUT.glob("*.html") if f.name not in keep]
    for n in stale:
        (OUT / n).unlink()
    urls = [URL, URL + "/contents", URL + "/sources"] + [f"{URL}/{s}" for s in ORDER]
    S.write(OUT / "sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(f"  <url><loc>{u}</loc><lastmod>{S.TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    S.write(OUT / "llms.txt", llms_txt())
    if "--og" in sys.argv:
        share_card()
    print(f"scale {BOOK['version']}: {len(ORDER)} pages + index, contents, search, all; {len(stale)} stale pages removed; sitemap {len(urls)} URLs")


if __name__ == "__main__":
    main()
