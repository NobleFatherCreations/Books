#!/usr/bin/env python3
"""Credit scan: does every book credit the people who coined the terms and frameworks it uses?

Owner rule (2026-12-06, after Dr Lisa A. Fontes flagged "perspecticide" used without crediting Evan Stark):
a coined term, named framework or named finding is credited, visibly, where readers meet it.

Pass 1, known terms: TERMS below maps a coined term to the surnames that count as crediting it. For each
occurrence the scan looks for one of those names within NEAR characters (credited where used), anywhere
else in the same book (credited elsewhere, e.g. a notes page), or nowhere (UNCREDITED).
Pass 2, unknown terms: phrases shaped like a named finding ("X effect", "X syndrome", "X theory"...) that
are not in TERMS and have no author or year within NEAR characters, listed for a human to triage.

Usage: python3 scripts/credit-scan.py            -> docs/CREDIT-SCAN.md
       python3 scripts/credit-scan.py --json     -> also docs/credit-scan.json
"""
import glob, html, json, os, re, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEAR = 900

BOOKS = [  # (slug, title, globs)  live copies only; _undeployed is skipped
    ("fracture", "The Fracture", ["library/fracture/**/*.html"]),
    ("feminine", "The Sovereign Divine Feminine", ["library/feminine/**/*.html"]),
    ("children", "Playground Protectors", ["library/children/**/*.html"]),
    ("wook", "The Festie Codex", ["library/wook/**/*.html"]),
    ("fractal", "The Fractal", ["library/fractal/**/*.html"]),
    ("fractal2", "Fractal²", ["library/fractal2/**/*.html"]),
    ("loop", "The Loop", ["library/loop/index.html"]),
    ("scale", "The Weighing", ["library/scale/**/*.html"]),  # multi-page since v5 (Dec 2026); index.html alone missed 72 pages
    ("faith", "The Sacred Divide", ["library/faith/**/*.html"]),
    ("festival", "The Festie Bible", ["library/festival/**/*.html"]),
    ("longafter", "The Long After", ["library/longafter/**/*.html"]),  # multi-page since v5 (Nov 2026); index.html alone missed 101 pages
    ("silence", "The Silence", ["library/silence/index.html"]),
    ("atwill", "At Will", ["library/atwill/index.html"]),
    ("repair", "The Repair", ["library/repair/index.html"]),
    ("slowtake", "The Slow Take", ["library/slowtake/index.html"]),
    ("shadowroot", "The Root", ["instruments/shadowroot/index.html"]),
    ("music", "The Listening Room", ["instruments/music/index.html"]),
]

# term regex -> credit names (any one counts). Coined terms, named frameworks and named findings only.
TERMS = {
    r"perspecticide": "Stark|Fontes",
    r"coercive control": "Stark",
    r"gaslight(?:ing|ed|s)?": "Hamilton|Gas Light|Gaslight \\(19|Stern|Sweet",
    r"DARVO": "Freyd",
    r"betrayal trauma|institutional betrayal": "Freyd",
    r"emotional blackmail|fear, obligation,? and guilt": "Forward",
    r"trauma[- ]bond(?:s|ing|ed)?|traumatic bonding|betrayal bond": "Dutton|Painter|Carnes",
    r"love[- ]bomb(?:s|ing|ed)?": "Singer|Unification|Moon",
    r"forced teaming": "de Becker|Becker",
    r"double bind": "Bateson",
    r"four horsemen": "Gottman",
    r"stonewalling": "Gottman",
    r"bids? for (?:connection|attention)": "Gottman",
    r"repair attempts?": "Gottman",
    r"turning toward": "Gottman",
    r"magic ratio|5:1 ratio|five[- ]to[- ]one ratio": "Gottman",
    r"thought[- ]terminating clich\w*|thought-stopping clich\w*": "Lifton",
    r"loaded language|milieu control|sacred science|dispensing of existence|demand for purity|doctrine over person|mystical manipulation": "Lifton",
    r"thought reform": "Lifton",
    r"BITE model": "Hassan",
    r"chart of coercion": "Biderman",
    r"power and control wheel|Duluth (?:model|wheel)": "Duluth|Pence",
    r"cycle of (?:violence|abuse)": "Walker",
    r"learned helplessness": "Seligman|Maier",
    r"learned optimism": "Seligman",
    r"cognitive dissonance": "Festinger",
    r"attachment (?:theory|styles?)|(?:anxious|avoidant|secure|disorgani[sz]ed) attachment": "Bowlby|Ainsworth|Hazan|Shaver|Main",
    r"drama triangle": "Karpman",
    r"narcissistic supply": "Fenichel|Vaknin|Kernberg",
    r"flying monkeys?": "Baum|Oz",
    r"intermittent reinforcement|variable[- ]ratio|variable reward": "Skinner|Ferster",
    r"operant conditioning": "Skinner",
    r"classical conditioning": "Pavlov",
    r"stockholm syndrome": "Bejerot|Ochberg",
    r"moral injury": "Shay|Litz",
    r"complex PTSD|C-PTSD|CPTSD": "Herman|Walker",
    r"window of tolerance": "Siegel",
    r"name it to tame it|hand model of the brain|flipped (?:your |my |their |the )?lid": "Siegel",
    r"polyvagal": "Porges",
    r"fawn(?:ing)? response|\bfawning\b": "Walker",
    r"fight[- ]or[- ]flight": "Cannon",
    r"body keeps the score": "van der Kolk|Kolk",
    r"adverse childhood experiences?|\bACEs\b": "Felitti|Anda",
    r"post[- ]traumatic growth": "Tedeschi|Calhoun",
    r"moral disengagement": "Bandura",
    r"self[- ]efficacy": "Bandura",
    r"banality of evil": "Arendt",
    r"bystander effect|diffusion of responsibility": "Darley|Latan",
    r"groupthink": "Janis|Whyte",
    r"spiral of silence": "Noelle-Neumann|Noelle",
    r"overton window": "Overton|Lehman",
    r"manufactur(?:ing|ed) consent": "Chomsky|Herman|Lippmann",
    r"filter bubbles?": "Pariser",
    r"surveillance capitalism": "Zuboff",
    r"attention economy": "Simon|Goldhaber|Davenport|Beck",
    r"enshittification": "Doctorow",
    r"dark patterns?": "Brignull",
    r"hook(?:ed)? model": "Eyal",
    r"infinite scroll": "Raskin",
    r"persuasive technology|captology|behavior model": "Fogg",
    r"context collapse": "Marwick|boyd|Wesch",
    r"parasocial": "Horton|Wohl",
    r"\bnudge theory|\bnudges?\b(?= (?:people|users|you|us))": "Thaler|Sunstein",
    r"loss aversion|prospect theory": "Kahneman|Tversky",
    r"availability heuristic|anchoring (?:bias|effect)": "Kahneman|Tversky",
    r"system 1|system 2|thinking, fast and slow": "Kahneman|Stanovich",
    r"confirmation bias": "Wason",
    r"illusory truth": "Hasher",
    r"just[- ]world (?:hypothesis|belief|fallacy)|belief in a just world": "Lerner",
    r"fundamental attribution error": "Ross",
    r"cognitive load": "Sweller",
    r"flow state|state of flow": "Csikszentmihalyi",
    r"hierarchy of needs|peak experiences?": "Maslow",
    r"growth mindset|fixed mindset": "Dweck",
    r"emotional intelligence": "Salovey|Mayer|Goleman",
    r"hedonic treadmill|hedonic adaptation": "Brickman|Campbell|Frederick",
    r"paradox of choice": "Schwartz",
    r"tragedy of the commons": "Hardin|Lloyd",
    r"prisoner'?s dilemma": "Flood|Dresher|Tucker",
    r"streisand effect": "Masnick",
    r"overjustification": "Lepper|Deci",
    r"self[- ]determination theory|intrinsic motivation": "Deci|Ryan",
    r"locus of control": "Rotter",
    r"impost[eo]r (?:syndrome|phenomenon)": "Clance|Imes",
    r"burn-?out": "Freudenberger|Maslach",
    r"emotional labou?r": "Hochschild",
    r"second shift": "Hochschild",
    r"toxic masculinity": "Bliss|Kupers",
    r"hegemonic masculinity": "Connell",
    r"male gaze": "Mulvey",
    r"intersectional(?:ity)?": "Crenshaw",
    r"collective unconscious|individuation|synchronicity|\banima\b|\banimus\b": "Jung",
    r"shadow work|shadow self": "Jung",
    r"hero'?s journey|monomyth": "Campbell",
    r"heroine'?s journey": "Murdock",
    r"triple goddess|maiden,? mother,? (?:and )?crone": "Graves",
    r"wild woman archetype|women who run with the wolves": "Pinkola|Est[eé]s",
    r"dark night of the soul": "John of the Cross",
    r"liminal(?:ity)?": "van Gennep|Gennep|Turner",
    r"communitas": "Turner",
    r"collective effervescence": "Durkheim",
    r"temporary autonomous zone": "Bey|Lamborn Wilson",
    r"radical (?:inclusion|self-reliance|self-expression)|ten principles": "Harvey|Burning Man",
    r"set and setting": "Leary|Zinberg",
    r"ego death|ego dissolution": "Leary|Grof|Alpert",
    r"default mode network": "Raichle",
    r"medium is the message": "McLuhan",
    r"simulacr\w+|hyperreal(?:ity)?": "Baudrillard",
    r"society of the spectacle": "Debord",
    r"panopticon": "Bentham|Foucault",
    r"biopower": "Foucault",
    r"moral panics?|folk devils?": "Cohen|Young",
    r"veil of ignorance": "Rawls",
    r"categorical imperative": "Kant",
    r"restorative justice": "Zehr|Eglash|Braithwaite",
    r"reintegrative shaming": "Braithwaite",
    r"broken windows": "Wilson|Kelling",
    r"new jim crow": "Alexander",
    r"psychological safety": "Edmondson|Kahn",
    r"radical candou?r": "Scott",
    r"nonviolent communication": "Rosenberg",
    r"\bI[- ]statements?|\bI[- ]messages?": "Gordon",
    r"active listening": "Rogers|Gordon|Farson",
    r"unconditional positive regard": "Rogers",
    r"love languages?": "Chapman",
    r"differentiation of self": "Bowen",
    r"enmeshment|enmeshed": "Minuchin",
    r"parentification|parentified": "Boszormenyi|Nagy|Minuchin",
    r"internal family systems": "Schwartz",
    r"radical acceptance|wise mind": "Linehan|Brach",
    r"dialectical behavio": "Linehan",
    r"cognitive distortions?": "Beck|Burns",
    r"\bMBSR\b|mindfulness-based stress": "Kabat-Zinn|Kabat",
    r"self[- ]compassion": "Neff",
    r"shame resilience": "Brown",
    r"spiritual bypass\w*": "Welwood",
    r"spiritual abuse": "Johnson|VanVonderen",
    r"religious trauma syndrome": "Winell",
    r"toxic faith": "Arterburn",
    r"undue influence": "Hassan|Singer",
    r"brainwash\w*": "Hunter|Lifton",
    r"apophenia": "Conrad",
    r"fractals?\b": "Mandelbrot",
    r"butterfly effect": "Lorenz",
    r"black swans?\b": "Taleb",
    r"antifragil\w+": "Taleb",
    r"tipping points?": "Gladwell|Grodzins|Schelling",
    r"weak ties": "Granovetter",
    r"social capital": "Putnam|Bourdieu|Coleman",
    r"bowling alone": "Putnam",
    r"cultural capital": "Bourdieu",
    r"imagined communit\w+": "Anderson",
    r"invent(?:ed|ion of) traditions?": "Hobsbawm",
    r"hyperobjects?": "Morton",
    r"zone of proximal development": "Vygotsky",
    r"theory of mind": "Premack|Woodruff",
    r"marshmallow test": "Mischel",
    r"tricky people": "Fitzgerald",
    r"bucket[- ]fill\w*": "McCloud|Clifton",
    r"zones of regulation": "Kuypers",
    r"\bPLURR?\b": "Bones",
    r"emotional contagion": "Hatfield",
    r"mere[- ]exposure": "Zajonc",
    r"foot[- ]in[- ]the[- ]door": "Freedman|Fraser",
    r"door[- ]in[- ]the[- ]face": "Cialdini",
    r"social proof": "Cialdini",
    r"halo effect": "Thorndike",
    r"pygmalion effect": "Rosenthal",
    r"barnum effect|forer effect": "Forer|Meehl",
    r"epistemic injustice|testimonial injustice|hermeneutical injustice": "Fricker",
    r"moral licensing": "Monin|Miller",
    r"culture of silence|pedagogy of the oppressed": "Freire",
    r"deep work|digital minimalism": "Newport",
    r"continuous partial attention": "Stone",
    r"amusing ourselves to death": "Postman",
    r"grey rock|gray rock": "Skylar",
    r"future faking": "de Becker|Becker",
    r"weaponi[sz]ed incompetence|strategic incompetence": "Sandberg|Danger|Argyris",
    r"sealioning": "Malki|Wondermark",
    r"motte[- ]and[- ]bailey": "Shackel",
    r"gish gallop": "Scott",
    r"firehose of falsehood": "Paul|Matthews|RAND",
    r"astroturf\w*": "Bentsen",
    r"kafka ?trap\w*": "Raymond",
    r"whataboutism|whataboutery": "O'Conaill|Healy|tu quoque",
    r"negging": "Strauss|Markovik|Mystery",
    r"catfish(?:ing|ed)?\b": "Schulman|Joost|Catfish \\(20",
    r"orbiting": "Iovine",
    r"breadcrumbing|bread-crumbing": "Navarro|Merriam-Webster|[Oo]rigin unclear",  # 2026-12-10: no source found for a Navarro coinage; an honest "origin unclear" or dictionary dating counts
    r"concern troll\w*": "Cox",
    r"tone policing": "Robot Hugs",
    r"computational propaganda": "Woolley|Howard",
    r"information laundering": "Klein",
    r"pig butchering|sha zhu pan": "Whittaker|sha zhu pan",
    r"coerced debt": "Littwin",
    r"maternal gatekeeping": "Allen|Hawkins",
    r"mobbing": "Leymann",
    r"victim[- ]blaming|blaming the victim": "Ryan",
    r"post-truth": "Tesich",
    r"pity play": "Stout",
    r"word salad": "Bleuler",
    r"ambient abuse": "Vaknin",
}

# THE HOUSE menu and the catalogue (same on every page) is not the book's own text
HOUSE = ["A shadow work practice", "Shadow work, guided", "shadow work practice", "One pattern runs the world", "The architecture, 29 sectors wide", "The architecture, 26 sectors wide",
         "The Fractal", "THE FRACTAL", "Fractal\u00b2", "Fractal\u00b2", "The Root"]

# Tier B: coined, but now everyday English. Credit once per book is good practice; not a must at every use.
TIER_B = {r"burn-?out", r"fight[- ]or[- ]flight", r"cognitive dissonance", r"confirmation bias", r"brainwash\w*", r"liminal(?:ity)?",
          r"tipping points?", r"black swans?\b", r"emotional intelligence", r"self[- ]efficacy", r"fractals?\b", r"intersectional(?:ity)?",
          r"hyperreal(?:ity)?|simulacr\w+" , r"simulacr\w+|hyperreal(?:ity)?", r"social capital", r"attachment (?:theory|styles?)|(?:anxious|avoidant|secure|disorgani[sz]ed) attachment",
          r"gaslight(?:ing|ed|s)?", r"love[- ]bomb(?:s|ing|ed)?", r"stonewalling", r"enmeshment|enmeshed", r"active listening", r"\bI[- ]statements?|\bI[- ]messages?",
          r"hierarchy of needs|peak experiences?", r"flow state|state of flow", r"growth mindset|fixed mindset", r"dark night of the soul", r"catfish(?:ing|ed)?\b",
          r"astroturf\w*", r"victim[- ]blaming|blaming the victim", r"post-truth", r"social proof", r"mobbing", r"parasocial", r"tragedy of the commons",
          r"prisoner'?s dilemma", r"butterfly effect", r"hero'?s journey|monomyth", r"self[- ]compassion", r"impost[eo]r (?:syndrome|phenomenon)", r"trauma[- ]bond(?:s|ing|ed)?|traumatic bonding|betrayal bond",
          r"moral panics?|folk devils?", r"groupthink", r"echo chambers?", r"filter bubbles?", r"dark patterns?", r"infinite scroll", r"panopticon", r"flying monkeys?", r"word salad",
          r"medium is the message", r"emotional labou?r", r"bucket[- ]fill\w*", r"complex PTSD|C-PTSD|CPTSD", r"collective unconscious|individuation|synchronicity|\banima\b|\banimus\b",
          r"shadow work|shadow self", r"intermittent reinforcement|variable[- ]ratio|variable reward", r"restorative justice", r"psychological safety", r"love languages?", r"cycle of (?:violence|abuse)",
          r"set and setting", r"ego death|ego dissolution", r"orbiting", r"halo effect", r"loss aversion|prospect theory", r"cognitive load", r"cognitive distortions?", r"spiritual bypass\w*", r"undue influence"}

FINDING = re.compile(r"\b((?:[A-Za-z][a-z'-]+\s){1,3}(?:effect|syndrome|theory|hypothesis|paradox|bias|fallacy|heuristic|principle|phenomenon|wheel|triangle|hierarchy|law))\b")
CITE = re.compile(r"\((?:[^()]{0,60})?(?:1[6-9]\d\d|20[0-2]\d)\)|\b(?:1[89]\d\d|20[0-2]\d)\b")
SKIP_FINDING = re.compile(r"^(?:the |a |an |this |that |its |his |her |their |our |same |side |net |no |any |one |of |and |in |for |to |real |whole |big |main |strong |knock-on |ripple |domino |placebo |nocebo )+|^(?:side|net|knock-on|ripple|domino|placebo|nocebo|greenhouse|conspiracy|game|music|film|string|number|big bang|germ|unified) ", re.I)


def text_of(path):
    t = open(path, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"(?is)<(style|svg|noscript)\b.*?</\1>", " ", t)
    t = re.sub(r"(?is)<script[^>]*application/ld\+json[^>]*>.*?</script>", " ", t)   # search-engine metadata: not where readers meet a term   # scripts kept: several books hold their chapters in JS strings
    t = t.replace("\\u2019", "\u2019").replace("\\u2014", "\u2014").replace("\\n", " ").replace("\\'", "'").replace('\\"', '"')
    t = re.sub(r"data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+", " ", t)
    t = re.sub(r"(?s)<!--.*?-->", " ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"\s+", " ", html.unescape(t))
    for h in HOUSE: t = t.replace(h, " ")
    return t


def scan(books):
    out = {}
    compiled = [(re.compile(r"(?<![\w-])(?:%s)(?![\w])" % k, re.I), k, re.compile(v)) for k, v in TERMS.items()]
    for slug, title, globs in books:
        files = sorted({f for g in globs for f in glob.glob(os.path.join(ROOT, g), recursive=True) if "/_" not in f.replace(ROOT, "")})
        texts = {os.path.relpath(f, ROOT): text_of(f) for f in files}
        whole = " ".join(texts.values())
        terms = {}
        for rx, key, names in compiled:
            hits, near = [], 0
            for f, t in texts.items():
                for m in rx.finditer(t):
                    win = t[max(0, m.start() - NEAR): m.end() + NEAR]
                    ok = bool(names.search(win))
                    near += ok
                    hits.append((f, ok, t[max(0, m.start() - 90): m.end() + 90]))
            if not hits: continue
            status = "credited" if near == len(hits) else ("partly" if near else ("elsewhere" if names.search(whole) else "UNCREDITED"))
            first_bad = next((h for h in hits if not h[1]), hits[0])
            terms[key] = {"tier": "B" if key in TIER_B else "A", "n": len(hits), "near": near, "status": status, "names": names.pattern, "file": first_bad[0], "ctx": first_bad[2]}
        unknown = defaultdict(lambda: [0, "", ""])
        for f, t in texts.items():
            for m in FINDING.finditer(t):
                ph = m.group(1).strip()
                if SKIP_FINDING.search(ph) or any(re.fullmatch(r"(?:%s)" % k, ph, re.I) for k in TERMS): continue
                win = t[max(0, m.start() - 300): m.end() + 300]
                if CITE.search(win): continue
                u = unknown[ph.lower()]; u[0] += 1
                if not u[1]: u[1], u[2] = f, t[max(0, m.start() - 80): m.end() + 80]
        out[slug] = {"title": title, "files": len(files), "words": len(whole.split()), "terms": terms,
                     "unknown": sorted(([k] + v for k, v in unknown.items()), key=lambda r: -r[1])}
    return out


def report(res):
    L = ["# Credit scan: every book", "", "Generated by `python3 scripts/credit-scan.py`. Rule: a coined term, named framework or named finding is credited where readers meet it.", "",
         "- **credited**: the originator is named within %d characters of every use." % NEAR,
         "- **partly**: named near some uses, not others.",
         "- **elsewhere**: never named near a use, but named somewhere else in the book (a notes page, an earlier chapter).",
         "- **UNCREDITED**: the originator's name does not appear anywhere in the book.",
         "- Pass 2 lists phrases shaped like a named finding with no author or year nearby. Most are ordinary English; a person triages them.", "",
         "| Book | Files | Words | Known terms | credited | partly | elsewhere | UNCREDITED |", "|---|---|---|---|---|---|---|---|"]
    for s, r in res.items():
        c = defaultdict(int)
        for v in r["terms"].values(): c[v["status"]] += 1
        L.append("| %s | %d | %d | %d | %d | %d | %d | **%d** |" % (r["title"], r["files"], r["words"], len(r["terms"]), c["credited"], c["partly"], c["elsewhere"], c["UNCREDITED"]))
    for s, r in res.items():
        L += ["", "## %s (`%s`)" % (r["title"], s), ""]
        rows = sorted(r["terms"].items(), key=lambda kv: ["UNCREDITED", "elsewhere", "partly", "credited"].index(kv[1]["status"]))
        if rows:
            L += ["| Term | Uses | Credited near | Status | Needs | Example (first uncredited use) |", "|---|---|---|---|---|---|"]
            for k, v in rows:
                L.append("| %s | %d | %d | %s | %s | `%s` %s |" % (k.split("|")[0].replace("\\b", "").replace("(?:", "(").replace("\\", ""), v["n"], v["near"], v["status"], v["names"].replace("|", " or ").replace("\\", ""), v["file"], v["ctx"].replace("|", "/")))
        else:
            L.append("No known coined terms found.")
        if r["unknown"]:
            L += ["", "Pass 2, to triage (top 25): " + "; ".join("%s (%d)" % (u[0], u[1]) for u in r["unknown"][:25])]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    # --book <slug>: scan one book and print only (the docs report is left as it is); --gate: exit 1 when a Tier A
    # term is UNCREDITED in that book (scripts/book/pipeline.sh uses both)
    one = sys.argv[sys.argv.index("--book") + 1] if "--book" in sys.argv else None
    res = scan([b for b in BOOKS if b[0] == one] if one else BOOKS)
    if one and not res:
        raise SystemExit(f"credit-scan: no book {one!r} in BOOKS")
    if not one:
        open(os.path.join(ROOT, "docs", "CREDIT-SCAN.md"), "w").write(report(res))
    if "--json" in sys.argv and not one:
        json.dump(res, open(os.path.join(ROOT, "docs", "credit-scan.json"), "w"), indent=1)
    for s, r in res.items():
        c = defaultdict(int)
        for v in r["terms"].values(): c[v["status"]] += 1
        a = [v for v in r["terms"].values() if v["tier"] == "A"]
        print("%-11s words %7d  terms %3d  credited %3d  partly %3d  elsewhere %3d  UNCREDITED %3d  | tier A not credited at use: %d" % (s, r["words"], len(r["terms"]), c["credited"], c["partly"], c["elsewhere"], c["UNCREDITED"], sum(v["status"] != "credited" for v in a)))
    if one and "--gate" in sys.argv:
        bad = [k.split("|")[0] for v in res.values() for k, x in v["terms"].items() if x["tier"] == "A" and x["status"] == "UNCREDITED"]
        if bad:
            print("credit gate FAILED: Tier A terms never credited:", ", ".join(bad)); sys.exit(1)
        print("credit gate passed: every Tier A term is credited somewhere in the book")
