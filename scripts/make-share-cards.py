#!/usr/bin/env python3
"""Redraw every book's share card (og.png, 1200x630) in The Long After's design, without rebuilding any pages.

Run:  python3 scripts/make-share-cards.py [slug ...]      (no slug = all of them)

The look lives in scripts/seo/seo_common.make_og (Long After colours and faces, the Noble Father figure
on the right). This file holds only the words, and the counts, which were checked against the built
books on 14 Dec 2026. When a book gains or loses chapters, change its count here and re-run.
The Repair is left out until its remake is live (its plan has 91 chapters; the live card is the old one).
"""
import shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/seo"))
import seo_common as S  # noqa: E402

# slug, title, kicker, tagline, output folder(s), URL path shown on the card
CARDS = [
    ("longafter", "The Long After", "Free to read · second edition · 83 chapters", "What happens once you've left.", ["library/longafter"]),
    ("scale", "The Weighing", "Free to read · 59 chapters", "How to be right about people.", ["library/scale"]),
    ("atwill", "At Will", "Free to read · 83 chapters", "The coercive workplace.", ["library/atwill"]),
    ("silence", "The Silence", "Free to read · 81 chapters", "For men nobody thought to ask.", ["library/silence"]),
    ("slowtake", "The Slow Take", "Free to read · 76 chapters", "Coercion in later life.", ["library/slowtake"]),
    ("loop", "The Loop", "Free to read · 74 chapters", "The machine that learns you.", ["library/loop"]),
    ("feminine", "The Sovereign Divine Feminine", "Free field guide · 42 chapters", "Psychological manipulation: tactics, names and counter-moves.", ["library/feminine"]),
    ("children", "Playground Protectors", "Free book for kids · 28 missions", "Spot the trick. Use your Power-Ups. Ask for help.", ["library/children"]),
    ("faith", "The Sacred Divide", "Free · 34 traditions · every claim sourced", "How institutional power works inside the world's faiths.", ["library/faith"]),
    ("festival", "The Festie Bible", "Free · 21 guides · 270 scenarios", "Know the pattern. Trust your body. Protect the magic.", ["library/festival"]),
    ("wook", "The Festie Codex", "Free field manual · 33 chapters", "Spot the predators. Look after each other. Get everyone home.", ["library/wook"]),
    ("fractal", "The Fractal", "Free to read · 30 techniques · 30 sectors", "One pattern. Every scale. Once you see it, you see it everywhere.", ["library/fractal"]),
    ("fracture", "The Fracture", "Free to read · 12 episodes · 195 sources", "Who received fifty trillion dollars, and how.", ["library/fracture"]),
    ("decoder", "The Pattern Decoder", "Free tool · 335 tactics", "Put a name to what is happening, and what you can do.",
     ["design/decoder-v15/assets", "instruments/playbook/site/f"], "playbook"),
]


def main(want):
    for row in CARDS:
        slug, title, kicker, sub, outs = row[:5]
        if want and slug not in want:
            continue
        book = {"slug": slug, "title": title, "path": row[5] if len(row) > 5 else slug}
        first = ROOT / outs[0]
        S.make_og(book, first, kicker, sub)
        for o in outs[1:]:
            if (ROOT / o).is_dir():
                shutil.copyfile(first / "og.png", ROOT / o / "og.png")
        print(f"{slug}: {', '.join(o + '/og.png' for o in outs)}")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
