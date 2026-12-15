#!/usr/bin/env python3
"""Write library/faith/codex.html, the reference edition the front page links to (/faith/codex).

Source: library/_undeployed/sacred-divide-v4-factchecked.html, HTML comments stripped (sites.json deployDir).
It repeats the book, so it is kept out of search (noindex, follow) and points to the book as the canonical copy.
Added 14 Dec 2026: the 14 Dec deploy left this file out and /faith/codex was a 404 on the live site.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
s = (ROOT / "library/_undeployed/sacred-divide-v4-factchecked.html").read_text()
s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
s = s.replace("<head>", '<head>\n<meta name="robots" content="noindex, follow">\n'
              '<link rel="canonical" href="https://noblefathercreations.com/faith">', 1)
# corrections the book already carries (owner's 14 Dec choices), applied to the reference edition too
FIXES = [("Note that crazy wisdom has never once been used to explain",
          "Note that in every case I found, crazy wisdom was never used to explain")]
for old, new in FIXES:
    assert old in s, old
    s = s.replace(old, new)
assert 'name="robots"' in s
(ROOT / "library/faith/codex.html").write_text(s)
print("library/faith/codex.html written")
