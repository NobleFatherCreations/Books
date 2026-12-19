#!/usr/bin/env python3
"""The redesign ledger (version 2, 18 Dec 2026): the only way a redesign phase can pass.

Every phase must leave files, this script checks them, and every result is tied to the fingerprint of the build it
was measured on. Three phases are HUMAN GATES: they pass only on an answer the owner typed, which this script finds
in the session's own record of the owner's messages. Nobody else's pick counts. Why: docs/redesign/ROOT-CAUSES.md.

  rd.py start  <slug> "<the owner's words>"       open a run in design/<slug>-rd/
  rd.py set    <slug> key=value ...               kind=book|scroll-film|tool|hub|page out=<staging> base=/x pages=a.html,b.html text=<snap> skin=<file>
  rd.py tools  <slug>                             probe skills, browser, vendored libraries
  rd.py status [<slug>] [--short]                 where the run is; what is NOT done first
  rd.py skill  <slug> <skill> "<what it gave>"    log a real Skill-tool run
  rd.py verify <slug> [--before|--directions|--hero]   take the pictures (this script takes them; hand-made ones are refused)
  rd.py pass   <slug> <phase>                     check the phase; refuses to skip ahead
  rd.py wait   <slug> pick|heropick|approve       HUMAN GATE: pictures are with the owner. End your turn.
  rd.py owner  <slug> <gate> <choice> "<the owner's exact words>"
  rd.py build  <slug>                             staging build (refused before the owner approved the hero)
  rd.py gates  <slug> <url> [click]               design-gates.mjs (and film-gate.sh for scroll films) on the current build
  rd.py deploy-ok <slug>                          exits 0 only if the owner approved this exact build
  rd.py sheethash <slug>                          hash of the directions sheet, for directions/GENERIC-REVIEW.md
  rd.py lint   <file.html> ...                    the craft-floor lint on any page
  rd.py report <slug> / close <slug>

Phases: order, before, strategy, references, ideas, directions, PICK, spec, hero, HEROPICK, build, verify, critic,
APPROVE, report. The process is .claude/skills/redesign/SKILL.md.
"""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
ROOT = Path(os.environ["RD_ROOT"]) if os.environ.get("RD_ROOT") else HERE      # RD_ROOT / RD_HOME: self-test only
HOME = Path(os.environ["RD_HOME"]) if os.environ.get("RD_HOME") else Path.home()
TESTING = bool(os.environ.get("RD_ROOT") or os.environ.get("RD_HOME"))
KINDS = ["book", "scroll-film", "tool", "hub", "page"]
GATES = {"pick": ["a", "b", "c", "mix", "none"], "heropick": ["approved", "rejected"], "approve": ["approved", "rejected"]}
YES = {"pick": ["a", "b", "c", "mix"], "heropick": ["approved"], "approve": ["approved"]}
TAGS = ["COLOR", "MOTION", "UI", "NAV", "INTERACTION", "TYPOGRAPHY"]
PHASES = ["order", "before", "strategy", "references", "ideas", "directions", "pick", "spec", "hero", "heropick", "build", "verify", "critic", "approve", "report"]
IDEA_SKILLS = ["impeccable", "frontend-design", "taste-skill", "emil-design-eng", "apple-design", "ui-ux-pro-max"]
CATEGORIES = ["display type", "reading type", "ground and colour", "page structure", "navigation", "signature interaction",
              "scroll and motion", "imagery and texture", "micro-details", "contents page", "chapter opening",
              "chapter ending", "dark theme", "discreet or safety look", "print", "share card",
              "signature tactile interaction", "cross-book thread", "surface and texture", "first paint and exit"]
JURY = ["first impression", "distinct identity", "typography", "colour and material", "layout and structure",
        "motion and interaction", "detail and finish", "phone experience", "fit to the subject"]
BAR = 9          # a critic round with every category at this is "ready to show the owner", never an approval
MAX_ROUNDS = 3   # critic rounds per build cycle


def die(msg):
    print("RD FAIL:", msg); sys.exit(1)


def run_dir(slug):
    return ROOT / "design" / f"{slug}-rd"


def load(slug):
    if TESTING and not slug.startswith("selftest-"):
        die("RD_ROOT / RD_HOME are for the self-test only (slug must start with selftest-)")
    f = run_dir(slug) / "LEDGER.json"
    if not f.exists():
        die(f"no redesign open for '{slug}'. Start one: python3 scripts/redesign/rd.py start {slug} \"<owner's words>\"")
    return json.loads(f.read_text())


def save(L):
    (run_dir(L["slug"]) / "LEDGER.json").write_text(json.dumps(L, indent=1) + "\n")


def build_sha(L):
    out = L.get("out")
    if not out or not (ROOT / out).is_dir():
        return None
    h = hashlib.sha256()
    for f in sorted((ROOT / out).rglob("*")):
        if f.is_file() and f.suffix in (".html", ".css", ".js", ".json", ".svg", ".webp", ".avif", ".woff2", ".png", ".jpg"):
            b = f.read_bytes()
            if f.suffix == ".html":   # dates stamped by the engine change every day; they are not the design
                b = re.sub(rb"20\d\d-\d\d-\d\d(T[\d:.+Z-]*)?", b"DATE", b)
            h.update(str(f.relative_to(ROOT / out)).encode()); h.update(b)
    return h.hexdigest()[:12]


def text(p):
    return p.read_text(encoding="utf-8") if p.exists() else ""


def need(cond, msg, errs):
    if not cond:
        errs.append(msg)


def reqs(D):
    """REQUIREMENTS.md rows: | R1 | what | source | STATUS | evidence |"""
    rows = []
    for m in re.finditer(r"^\|\s*(R\d+)\s*\|(.*?)\|(.*?)\|(.*?)\|(.*?)\|\s*$", text(D / "REQUIREMENTS.md"), re.M):
        rows.append({"id": m[1], "what": m[2].strip(), "source": m[3].strip(), "status": m[4].strip().upper(), "evidence": m[5].strip()})
    return rows


def jury_rounds(D):
    """jury/<sha>/critic-*.md, each with one ```json block {"scores":{category:n}, "cites":[files], "to_ten":{category:"..."}}"""
    out = {}
    for d in sorted((D / "critic").glob("*")) if (D / "critic").is_dir() else []:
        cs = []
        for f in sorted(d.glob("critic-*.md")):
            m = re.search(r"```json\s*(.*?)```", f.read_text(), re.S)
            if m:
                try:
                    cs.append(json.loads(m[1]))
                except Exception as e:
                    die(f"{f}: the json block does not parse ({e})")
        if cs:
            out[d.name] = cs
    return out


# ---------- one check per phase: returns a list of what is missing ----------

def check_order(L, D):
    e = []
    need(len(text(D / "ORDER.md").strip()) > 20, "ORDER.md: the owner's words, verbatim", e)
    b = text(D / "BRIEF.md")
    for h in ("## Subject and reader", "## Must keep", "## Must not", "## Conflicts settled", "## Live state"):
        need(h in b, f"BRIEF.md needs the section '{h}'", e)
    need(L.get("kind") in KINDS, "set the site kind: rd.py set <slug> kind=" + "|".join(KINDS), e)
    need(len(reqs(D)) >= 5, "REQUIREMENTS.md: one row per thing the owner asked and per standing contract (at least 5 rows: | R1 | what | source | TODO | |)", e)
    t = D / "TOOLS.json"
    need(t.exists(), "TOOLS.json: run `rd.py tools <slug>` (probes every skill and tool the process uses)", e)
    if t.exists():
        miss = [k for k, v in json.loads(t.read_text()).items() if v is not True and not k.startswith("vendored:")]
        need(not miss or "## Missing tools told to the owner" in b,
             f"tools missing {miss}: say so to the owner in one sentence and record it in BRIEF.md under '## Missing tools told to the owner'", e)
    return e


def check_before(L, D):
    e = []
    shots = list((D / "before").glob("*.jpg")) if (D / "before").is_dir() else []
    need(len(shots) >= 4, "before/: at least 4 screenshots of what exists now (phone and desktop): `rd.py verify <slug> --before`", e)
    e += manifest_bad(L, "before", shots)
    g = text(D / "before" / "GENERIC.md")
    cites = set(re.findall(r"[\w./-]+\.jpg", g))
    need(len(re.findall(r"^- ", g, re.M)) >= 5 and len(cites) >= 3,
         "before/GENERIC.md: a FRESH agent (not you) lists at least 5 things that read as generic or broken, each citing a before/*.jpg", e)
    for c in cites:
        need((D / "before" / Path(c).name).exists(), f"before/GENERIC.md cites {c}, which does not exist", e)
    return e


def check_references(L, D):
    e = []
    r = text(D / "REFERENCES.md")
    need(len(re.findall(r"^### ", r, re.M)) >= 5, "REFERENCES.md: at least 5 real references, each under its own '### name (url or file)' heading", e)
    need(len(re.findall(r"^steal:", r, re.M | re.I)) >= 5, "REFERENCES.md: each reference needs a 'steal:' line (the one concrete technique we take)", e)
    need(re.search(r"^seen:", r, re.M | re.I), "REFERENCES.md: each reference says how it was seen ('seen: screenshot <file>' or 'seen: not reachable from here, from memory')", e)
    need(len(re.findall(r"^why here:", r, re.M | re.I)) >= 5, "REFERENCES.md: each reference needs 'why here:' (the line of STRATEGY.md it serves)", e)
    need(len(re.findall(r"^measured:", r, re.M | re.I)) >= 3, "REFERENCES.md: at least 3 references carry 'measured:' numbers (grid columns and ratios, type sizes and scale ratio, spacing, easing), or 'measured: could not, <why>'", e)
    tags = {t for t in TAGS if re.search(r"^tags:.*\b" + t + r"\b", r, re.M | re.I)}
    need(len(tags) >= 3, f"REFERENCES.md: 3-4 benchmarks from docs/design-catalogue/TOP-100-BENCHMARKS.md across at least 3 different tags ('tags: COLOR'); has {sorted(tags)}", e)
    last = text(ROOT / "content/design/last-benchmarks.txt").strip()
    run, _, last = last.rpartition("\t")          # "slug:started<TAB>set"; a re-check of this same run is not a repeat
    if run == f"{L['slug']}:{L['started']}":
        last = ""
    names = sorted(x.strip().lower() for x in re.findall(r"^### (.+)$", r, re.M))
    need(not last or "|".join(names) != last, "REFERENCES.md uses exactly the same set as the last redesign: change at least one (no repeating looks)", e)
    return e


def check_strategy(L, D):
    e = []
    s = text(D / "STRATEGY.md")
    for h in ("## Reader", "## Job", "## Feeling", "## Content", "## Site map", "## First screen", "## Only here", "## Refuse"):
        m = re.search(re.escape(h) + r"\s*\n(.*?)(?=\n## |\Z)", s, re.S)
        need(m and len(m[1].strip()) >= 40, f"STRATEGY.md needs '{h}' with real content (40+ characters)", e)
    need(not re.search(r"#[0-9a-fA-F]{6}\b", s), "STRATEGY.md is not a look: no colours in it", e)
    return e


def check_ideas(L, D):
    e = []
    logged = {s["name"] for s in L.get("skills", [])}
    for s in IDEA_SKILLS:
        need(s in logged, f"skill '{s}' has not been run and logged (Skill tool, then `rd.py skill {L['slug']} {s} \"...\"`)", e)
        n = len(re.findall(r"^- IDEA:", text(D / "ideas" / f"{s}.md"), re.M))
        need(n >= 5, f"ideas/{s}.md: at least 5 lines starting '- IDEA:' that came out of that skill for THIS site (has {n})", e)
        e += loaded_bad(s, text(D / "ideas" / f"{s}.md"))
    c = text(D / "ideas" / "CONCEPTS.md")
    n = min(len(re.findall(r"^%s:" % k, c, re.M | re.I)) for k in ("seed", "signature", "structure"))
    need(n >= 12, f"ideas/CONCEPTS.md: 12 concept seeds, each with 'seed:', 'signature:' and 'structure:' lines (has {n})", e)
    need(len(re.findall(r"^verdict:\s*kept", c, re.M | re.I)) >= 3 and len(re.findall(r"^verdict:\s*killed", c, re.M | re.I)) >= 3,
         "ideas/CONCEPTS.md: each seed ends 'verdict: kept' or 'verdict: killed, <why>'; at least 3 kept and 3 killed", e)
    t = text(D / "TECHNIQUES.md").lower()
    for c in CATEGORIES:
        need(re.search(r"^\|\s*" + re.escape(c) + r"\s*\|.*\|\s*(use|not)\b.*\|", t, re.M),
             f"TECHNIQUES.md: a row for '{c}' (| category | technique | USE or NOT | which skill or reference it came from |)", e)
    return e


def check_directions(L, D):
    e = []
    dd = D / "directions"
    for k in "abc":
        need((dd / k / "index.html").exists() and (dd / k / "chapter.html").exists(),
             f"directions/{k}/: index.html and chapter.html, built on the site's real words", e)
        need((dd / "shots" / f"{k}-phone-index.jpg").exists(), f"directions/shots/{k}-phone-index.jpg (run `rd.py verify <slug> --directions`)", e)
    dtxt = text(dd / "DIRECTIONS.md")
    for k in ("concept", "structure", "type", "material", "signature", "motion", "stance", "risk", "benchmarks"):
        need(len(re.findall(r"^%s:" % k, dtxt, re.M | re.I)) >= 3, f"directions/DIRECTIONS.md: a '{k}:' line for each of the three", e)
    for k in ("structure", "type", "signature"):
        vals = [v.strip().lower() for v in re.findall(r"^%s:(.*)$" % k, dtxt, re.M | re.I)][:3]
        need(len(set(vals)) == len(vals), f"directions share the same '{k}:' line: they must differ in structure, type and signature, not colour", e)
    dj = dd / "distinct.json"
    need(dj.exists(), "directions/distinct.json (written by `rd.py verify <slug> --directions`)", e)
    if dj.exists():
        for f in json.loads(dj.read_text()).get("fails", []):
            e.append("directions are not distinct enough: " + f)
    need((dd / "directions-sheet.png").exists(), "directions/directions-sheet.png: the side-by-side picture the owner sees (rd.py verify <slug> --directions)", e)
    e += manifest_bad(L, "directions", [dd / "directions-sheet.png"])
    if not e:
        e += directions_craft(L, D)
    return e


# ---------- 19 Dec 2026: rules added after the owner rejected three Loop directions on sight
# ("I don't see how any of the design skills were used to come up with that look"). Running a skill is not using it.

SKILLS_HOME = HERE / ".claude" / "skills"
PLAYBOOKS = {"impeccable": ["reference/new-work.md", "reference/craft-floor.md"]}   # must be read, not only the SKILL.md


def loaded_bad(skill, body):
    """ideas/<skill>.md names the skill files it actually read ('loaded: reference/new-work.md') and quotes what the
    skill returned ('returned: ...'). Paths must exist under the skill's folder."""
    e = []
    paths = [x.strip() for x in re.findall(r"^loaded:\s*(.+)$", body, re.M | re.I)]
    need(paths, f"ideas/{skill}.md: 'loaded: <file>' lines naming the skill's own files you read (start with SKILL.md)", e)
    for x in paths:
        need((SKILLS_HOME / skill / x).exists(), f"ideas/{skill}.md: loaded '{x}' does not exist in .claude/skills/{skill}/", e)
    for x in PLAYBOOKS.get(skill, []):
        need(x in paths, f"ideas/{skill}.md: the playbook '{x}' must be read and named on a 'loaded:' line", e)
    need(len(re.findall(r"^returned:", body, re.M | re.I)) >= 3,
         f"ideas/{skill}.md: at least 3 'returned:' lines saying what the skill actually gave back (off-brief parts included)", e)
    return e


def sections(body):
    """'## a' / '## b' / '## c' blocks of a directions file"""
    out = {}
    for m in re.finditer(r"^## ([abc])\b.*?\n(.*?)(?=^## [abc]\b|\Z)", body, re.M | re.S):
        out[m[1]] = m[2]
    return out


def craft_lint(html):
    """The impeccable craft floor's refuse list, the parts a script can see (reference/craft-floor.md). Every one of these
    was on the three Loop directions the owner rejected on 19 Dec 2026."""
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    rules = re.findall(r"([^{}]+)\{([^{}]*)\}", css)
    bad = []
    boxed = [sel.strip() for sel, body in rules if re.search(r"(^|;)\s*border\s*:\s*[\d.]+px", body) and "border-radius" in body]
    if len(boxed) >= 5:
        bad.append(f"bordered-box kit: {len(boxed)} rules draw a bordered rounded box ({', '.join(boxed[:5])}...); cards and outlined boxes are the lazy container")
    mono = [sel.strip() for sel, body in rules if re.search(r"var\(--mono\)|monospace|\bMono\b", body) and not re.search(r"\b(code|pre|kbd|samp|data|num|figure|table|td)\b|@font-face|:root", sel)]
    if len(mono) >= 5:
        bad.append(f"monospace as a costume: {len(mono)} non-data rules set mono ({', '.join(mono[:5])}...); mono is for code, data or measurement")
    if re.search(r"box-shadow\s*:(?:[^;{}]*,)?\s*(?:inset\s+)?-?[\d.]+(?:px)?\s+-?(?:[2-9]|\d{2,})(?:\.\d+)?px\s+0(?:px)?\s+(?!-?[\d.]+px)", css):
        bad.append("hard offset shadow (zero blur): a costume, not a depth system")
    if re.search(r"text-transform\s*:\s*uppercase", css) and re.search(r"letter-spacing\s*:\s*0?\.\d+em", css):
        bad.append("tracked uppercase label (eyebrow): banned by the craft floor")
    if re.search(r"(-webkit-)?background-clip\s*:\s*text", css):
        bad.append("gradient text")
    if re.search(r"border-(left|right)\s*:\s*([2-9]|\d\d)px", css):
        bad.append("coloured side border above 1px on a block")
    return bad


def run_node(args):
    r = subprocess.run(["node", *args], cwd=HERE, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def _rgb(hexs):
    h = hexs.lstrip("#"); return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def _lab(c):
    v = [x / 255 for x in c]; v = [((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in v]
    x = (v[0] * .4124 + v[1] * .3576 + v[2] * .1805) / .95047; y = v[0] * .2126 + v[1] * .7152 + v[2] * .0722
    z = (v[0] * .0193 + v[1] * .1192 + v[2] * .9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    return (116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z)))


def page_grounds(css):
    """the page's background colours: html, body and :root backgrounds, with var() resolved from the CSS"""
    vars_ = {}
    for n, v in re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{6})\b", css):
        vars_.setdefault(n, []).append(v)                  # every theme's value (light and dark)
    out = set()
    for sel, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        if re.search(r"(^|[\s,])(html|body|:root)\b", sel):
            for v in re.findall(r"background(?:-color)?\s*:\s*([^;}]+)", body):
                out |= {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", v)}
                for name in re.findall(r"var\((--[\w-]+)\)", v):
                    out |= {c.upper() for c in vars_.get(name, [])}
    return out


def negatives_bad(slug, html):
    """content/design/HARD-NEGATIVES.md: rejected faces, grounds, colours and css patterns, by site or for all."""
    neg = text(ROOT / "content/design/HARD-NEGATIVES.md") or text(HERE / "content/design/HARD-NEGATIVES.md")
    scope_as = os.environ.get("RD_NEG_SCOPE") if TESTING else None      # self-test only: check a test run as a real site
    css = " ".join(re.findall(r"<style[^>]*>(.*?)</style>", html, re.S))
    fams = {norm(x) for x in re.findall(r"font-family\s*:\s*[\"']?([^;\"',}]+)", css)}
    cols = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", css)}
    grounds = page_grounds(css)
    dist = lambda a, b: sum((x - y) ** 2 for x, y in zip(_lab(_rgb(a)), _lab(_rgb(b)))) ** .5
    bad = []
    for kind, val, scope, why in re.findall(r"^- (font|ground|colour|css):\s*(.+?)\s*\|\s*([\w-]+)\s*\|\s*(.+)$", neg, re.M):
        if scope not in ("all", slug, scope_as):
            continue
        if kind == "font" and any(f == norm(val) or f.startswith(norm(val)) for f in fams):
            bad.append(f"hard negative: the face '{val}' ({why})")
        elif kind in ("ground", "colour"):
            for c in (grounds if kind == "ground" else cols):
                if dist(c, val) < (3 if kind == "ground" else 5):
                    bad.append(f"hard negative: {kind} {c} is {dist(c, val):.1f} from {val} ({why})"); break
        elif kind == "css" and re.search(val, css, re.I | re.S):
            bad.append(f"hard negative: {why}")
    return bad


def floor_shots(D):
    """phone screenshots of the benchmarks named in REFERENCES.md (references/benchmarks/<n>-<slug>/phone.jpg)"""
    out = []
    for p in re.findall(r"references/benchmarks/[\w.-]+", text(D / "REFERENCES.md")):
        f = HERE / p / "phone.jpg" if (HERE / p / "phone.jpg").exists() else None
        if f and f not in out:
            out.append(f)
    return out[:4]


def directions_craft(L, D):
    """Everything a direction set must prove before the owner sees it."""
    e = []
    dd = D / "directions"
    pages = {k: [dd / k / "index.html", dd / k / "chapter.html"] for k in "abc"}
    html = {k: " ".join(text(f) for f in fs) for k, fs in pages.items()}
    # 1. frontend-design's own two-pass plan, per direction, before code
    plan = sections(text(dd / "PLAN.md"))
    for k in "abc":
        b = plan.get(k, "")
        need(len(set(re.findall(r"#[0-9a-fA-F]{6}\b", b))) >= 4, f"directions/PLAN.md '## {k}': 4-6 named colours as hex (frontend-design plan pass)", e)
        need(re.search(r"^type:", b, re.M) and "```" in b, f"directions/PLAN.md '## {k}': a 'type:' line and a text wireframe in a ``` block", e)
        m = re.search(r"^craft:\s*(.+)$", b, re.M)
        need(m and re.search(r"shader|glsl|webgl|svg filter|feturbulence|procedural|canvas|spring|physics", m[1], re.I),
             f"directions/PLAN.md '## {k}': 'craft:' the custom shader, procedural SVG or canvas, or spring physics this direction is built on (owner's lock-down: not stock CSS effects)", e)
        m = re.search(r"^review:\s*(.+)$", b, re.M)
        need(m and len(m[1]) >= 60, f"directions/PLAN.md '## {k}': 'review:' what in the first plan was a generic default and what you changed (frontend-design second pass)", e)
    # 2. every idea that reaches a picture is traced to the skill that gave it
    ideas = {s: norm(" ".join(re.findall(r"^- IDEA:(.*)$", text(D / "ideas" / f"{s}.md"), re.M))) for s in IDEA_SKILLS}
    tr = sections(text(dd / "TRACE.md"))
    for k in "abc":
        rows = re.findall(r"^- uses ([\w-]+):\s*\"([^\"]+)\"\s*->\s*(\S+)", tr.get(k, ""), re.M)
        need(len(rows) >= 8, f"directions/TRACE.md '## {k}': at least 8 lines '- uses <skill>: \"<words from an IDEA line>\" -> <selector on the page>' (has {len(rows)})", e)
        need({r[0] for r in rows} >= set(IDEA_SKILLS), f"directions/TRACE.md '## {k}': every idea skill used at least once; missing {sorted(set(IDEA_SKILLS) - {r[0] for r in rows})}", e)
        for sk, q, sel in rows:
            if sk not in ideas:
                e.append(f"directions/TRACE.md '## {k}': '{sk}' is not an idea skill"); continue
            need(len(q) >= 25 and norm(q) in ideas[sk], f"directions/TRACE.md '## {k}': \"{q[:50]}\" is not found in an IDEA line of ideas/{sk}.md (quote at least 25 characters word for word)", e)
            tok = sel.strip("[].#")
            need(tok and tok in html[k], f"directions/TRACE.md '## {k}': '{sel}' is not on the page {k}/index.html or chapter.html (the idea did not reach the picture)", e)
    # 3. sizes come from the measured references, not from the eye
    refs = [x.strip().lower() for x in re.findall(r"^### (.+)$", text(D / "REFERENCES.md"), re.M)]
    tk = sections(text(dd / "TOKENS.md"))
    for k in "abc":
        b = tk.get(k, "")
        for key in ("scale", "measure", "leading", "spacing"):
            m = re.search(r"^%s:\s*(.+)$" % key, b, re.M | re.I)
            need(m and any(r.split("(")[0].strip() in m[1].lower() for r in refs if r),
                 f"directions/TOKENS.md '## {k}': '{key}:' with the number and the REFERENCES.md reference it was measured from", e)
        m = re.search(r"^measure:\s*([\d.]+)\s*ch", b, re.M | re.I)
        need(m and re.search(r"max-width\s*:\s*%sch" % re.escape(m[1]), html[k]), f"directions/TOKENS.md '## {k}': the measure (Nch) must be the reading column's max-width on the page", e)
        m = re.search(r"^leading:\s*([\d.]+)", b, re.M | re.I)
        need(m and re.search(r"/\s*%s\b|line-height\s*:\s*%s\b" % (re.escape(m[1]), re.escape(m[1])), html[k]), f"directions/TOKENS.md '## {k}': the leading must be the body line-height on the page", e)
    # 4. the craft floor a script can see, the impeccable detector, and the four standards, on every page
    waive = text(dd / "WAIVERS.md")
    for k, fs in pages.items():
        for f in fs:
            for b in craft_lint(text(f)):
                e.append(f"{k}/{f.name}: craft floor: {b}")
    rc, out = run_node([str(SKILLS_HOME / "impeccable/scripts/detect.mjs"), "--no-config", "--no-advisory", "--json"] + [str(f) for fs in pages.values() for f in fs if f.exists()])
    try:
        for x in json.loads(out[out.index("["):]):
            if not re.search(r"^- %s:.{20,}" % re.escape(x["antipattern"]), waive, re.M):
                e.append(f"impeccable detector: {x['antipattern']} in {Path(x['file']).parent.name}/{Path(x['file']).name} (fix it, or waive it in directions/WAIVERS.md '- {x['antipattern']}: <reason>')")
    except Exception:
        e.append("impeccable detector did not run: " + out[-200:])
    for k in "abc":
        f = dd / k / "index.html"
        if not f.exists():
            continue
        o = dd / "standards" / k
        run_node([str(HERE / "scripts/redesign/standards.mjs"), "file://" + str(f.resolve()), str(o)])
        try:
            for x in json.loads((o / "standards.json").read_text())["results"]:
                if x["result"] == "FAIL":
                    e.append(f"{k}/index.html standard {x['std']}: {x['what']} -- {x['detail']}")
        except Exception:
            e.append(f"{k}/index.html: standards.mjs did not run")
    for k in "abc":
        for b in negatives_bad(L["slug"], html[k]):
            e.append(f"direction {k}: {b}")
        need(re.search(r"<canvas|getContext\(|<fe(Turbulence|DisplacementMap|Morphology)|requestAnimationFrame", html[k]),
             f"direction {k}: no canvas, SVG filter or animation-frame physics on the page; a bordered box is not the subject's object", e)
    # 4b. the Top 100 floor: the benchmarks' own pictures sit on the sheet, and the reviewer holds each direction to them
    need(len(floor_shots(D)) >= 2, "REFERENCES.md: name at least 2 benchmark folders (references/benchmarks/<n>-<slug>) on 'seen:' lines; their phone shots are the floor row of the sheet", e)
    # 5. not a repaint of a rejected set
    info = json.loads(text(dd / "distinct.json") or "{}").get("info", {})
    for rj in sorted((D / "rejected").glob("*/distinct.json")) if (D / "rejected").is_dir() else []:
        old = json.loads(rj.read_text()).get("info", {})
        for k, v in info.items():
            for ok, ov in old.items():
                need(v.get("display") != ov.get("display"), f"direction {k} uses the display face of rejected set {rj.parent.name} ({ov.get('display')}): do not repaint a rejected look", e)
    # 6. a fresh pictures-only reviewer finds nothing generic in THESE pictures
    g = text(dd / "GENERIC-REVIEW.md"); sheet = dd / "directions-sheet.png"
    m = re.search(r"^sheet:\s*([0-9a-f]{16})", g, re.M)
    need(m and sheet.exists() and m[1] == fhash(sheet), "directions/GENERIC-REVIEW.md: 'sheet: <hash>' of the current directions-sheet.png (`rd.py sheethash <slug>`); a review of older pictures does not count", e)
    for k in "abc":
        need(re.search(r"^floor %s:\s*(at|above) the floor\b.{20,}" % k, g, re.M | re.I),
             f"directions/GENERIC-REVIEW.md: 'floor {k}: at the floor, <why>' or 'above the floor, <why>': the reviewer holds direction {k} against the benchmark row on the sheet; 'below the floor' stops the sheet", e)
    need(re.search(r"^verdict:\s*no generic items", g, re.M | re.I) and not re.findall(r"^- ", g, re.M),
         "directions/GENERIC-REVIEW.md: a FRESH agent, given only the pictures, lists every generic, templated or unfinished item; the sheet goes to the owner only when it lists none ('verdict: no generic items')", e)
    return e


def gate_check(gate):
    def chk(L, D):
        d = decision(L, D, gate)
        w = L.get("waits", {}).get(gate)
        if not w:
            return [f"HUMAN_GATE '{gate}': send the pictures to the owner, run `rd.py wait {L['slug']} {gate}`, and END YOUR TURN"]
        if not d or d["at"] < w["at"]:
            return [f"HUMAN_GATE '{gate}': FATAL. No answer typed by the owner since the pictures were sent. Nobody else may answer. End your turn and wait."]
        if d["choice"] not in YES[gate]:
            return [f"HUMAN_GATE '{gate}': the owner answered '{d['choice']}'. That does not pass this gate"]
        if d.get("stamp") != stamp_for(L, D, gate):
            return [f"HUMAN_GATE '{gate}': the pictures or the build changed after the owner answered. Send the new ones and wait again"]
        return []
    return chk


def check_spec(L, D):
    e = []
    d = text(D / "DESIGN.md")
    need(d.startswith("---") and "colors:" in d and "typography:" in d, "DESIGN.md: token front matter (colors:, typography:) then the reasons, in the DESIGN.md format", e)
    s = text(D / "STRUCTURE.md")
    m = re.search(r"^label:\s*(redesign|restyle)\b", s, re.M | re.I)
    need(m, "STRUCTURE.md: 'label: redesign' or 'label: restyle' (honest name for the work)", e)
    rebuilt = re.search(r"## Rebuilt(.*?)(?=\n## |\Z)", s, re.S)
    n = len(re.findall(r"^- ", rebuilt[1], re.M)) if rebuilt else 0
    if m and m[1].lower() == "redesign":
        need(n >= 4, f"STRUCTURE.md '## Rebuilt': a redesign changes structure, not paint; list at least 4 structures that are rebuilt (has {n}). Otherwise label it restyle and tell the owner", e)
    need("## Kept" in s, "STRUCTURE.md '## Kept': what is reused from the old build, said plainly", e)
    need("```" in s, "STRUCTURE.md: a fenced text wireframe for each page type, phone and desktop", e)
    for h in ("## Budget", "## Derivation", "## Signature interaction", "## First paint and exit"):
        need(h in d, f"DESIGN.md needs '{h}'" + {"## Derivation": " (the arithmetic: type scale ratio and clamp() formula, grid proportions, easing, each traced to a measured reference)",
             "## Budget": " (one lead idea, one signature move, one type system, one accent, at most three effects per screen)",
             "## Signature interaction": " (what the hand does, what answers, the reduced-motion form, the GPU cost)",
             "## First paint and exit": " (how text shows before any script or font; where the exit sits on a phone)"}[h], e)
    for mk in ("data-exit", "data-signature", "data-thread"):
        need(mk in d, f"DESIGN.md must name the element that carries [{mk}] (scripts/redesign/standards.mjs checks it on the build)", e)
    return e


def check_hero(L, D):
    e = []
    h = D / "hero"
    need((h / "index.html").exists(), "hero/index.html: ONLY the first screen, real words, built to the spec", e)
    need((h / "reference.jpg").exists(), "hero/reference.jpg: the screenshot of the measured benchmark this hero answers to", e)
    need((h / "side-by-side.jpg").exists(), "hero/side-by-side.jpg (rd.py verify <slug> --hero)", e)
    e += manifest_bad(L, "hero", [h / "side-by-side.jpg"])
    a = text(h / "AUDIT.md")
    for k in ("## Reference fidelity", "## Phone GPU and memory", "## Contrast", "## Trauma-safety", "## What is still weak"):
        m = re.search(re.escape(k) + r"\s*\n(.*?)(?=\n## |\Z)", a, re.S)
        need(m and len(m[1].strip()) >= 40, f"hero/AUDIT.md needs '{k}' (argue against your own work; 40+ characters)", e)
    need(len(re.findall(r"^round \d+:", a, re.M | re.I)) >= 3, "hero/AUDIT.md: at least 3 'round N:' lines, one per rework of the hero against the reference", e)
    for b in craft_lint(text(h / "index.html")):
        e.append("hero/index.html: craft floor: " + b)
    tr = text(h / "TRACE.md")
    rows = re.findall(r"^- uses ([\w-]+):\s*\"([^\"]+)\"\s*->\s*(\S+)", tr, re.M)
    need(len(rows) >= 8 and all(r[2].strip("[].#") in text(h / "index.html") for r in rows),
         "hero/TRACE.md: at least 8 '- uses <skill>: \"<IDEA words>\" -> <selector>' lines whose selectors are on the hero (the picked direction's trace, carried over)", e)
    return e


def text_changed(L):
    """Pages whose reader-visible words differ from the snapshot (same rule as scripts/book/text-diff.py), leaving
    out the pages named in text_except. A page missing from the build counts as changed."""
    import html as _h
    def text(h):
        h = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S | re.I)
        return re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
    snap = json.loads((ROOT / L["text"]).read_text())
    skip = set(filter(None, (L.get("text_except") or "").split(",")))
    out = ROOT / L["out"]; bad = []
    for name, v in snap.items():
        if name in skip: continue
        f = out / name
        if not f.exists() or text(f.read_text(encoding="utf-8")) != v["text"]: bad.append(name)
    return bad

def check_build(L, D):
    e = []
    need(L.get("build") and L.get("out"), "set the build: rd.py set <slug> build=\"<command>\" out=<folder>", e)
    sha = build_sha(L)
    need(sha, "the build folder does not exist yet: run the build", e)
    if L.get("text") and sha:
        bad = text_changed(L)
        need(not bad, "the words changed on %d page(s): %s. Fix them, or name pages whose words the redesign is allowed to change with rd.py set <slug> text_except=index.html (they are listed in the report)" % (len(bad), ", ".join(bad[:8])), e)
    elif not L.get("text"):
        need(L.get("text_free"), "no text snapshot set: rd.py set <slug> text=<snap.json> (frozen words), or text_free=1 if the owner allowed new copy", e)
    return e


def check_verify(L, D):
    e = []
    sha = build_sha(L)
    v = D / "verify" / str(sha)
    m = v / "measures.json"
    if not m.exists():
        return [f"the current build ({sha}) has not been verified: `rd.py verify {L['slug']}`. Earlier runs were on other builds and do not count"]
    M = json.loads(m.read_text())
    for f in M.get("fails", []):
        e.append("floor failed: " + f)
    e += manifest_bad(L, "build:" + str(sha), [v / x for x in M.get("sheets", [])])
    need(len(text(v / "AUDITS.md").strip()) > 80, f"verify/{sha}/AUDITS.md: findings of better-accessibility and web-perf on this build (and no-ai-slop for any words you wrote)", e)
    g = L.get("gates", {}).get(str(sha))
    need(g and g.get("ok"), f"the gates have not passed on this build: rd.py gates {L['slug']} <url of the staging build> [click]", e)
    out = ROOT / L.get("out", "") if L.get("out") else None
    if out and out.is_dir():
        for f in sorted(out.rglob("*.html"))[:40]:
            for b in craft_lint(text(f)):
                e.append(f"{f.relative_to(out)}: craft floor: {b}")
    read = text(v / "READ.md")
    for s in M.get("sheets", []):
        mm = re.search(re.escape(s) + r"\s*[:|-]\s*(.{40,})", read)
        need(mm, f"verify/{sha}/READ.md: open {s} with the Read tool and write one line on what is actually in it ('{s}: ...', 40+ characters)", e)
    return e


def check_jury(L, D):
    e = []
    sha = build_sha(L)
    rounds = jury_rounds(D)
    if sha not in rounds:
        return [f"the current build ({sha}) has no jury. Dispatch ONE fresh critic (template: scripts/redesign/JURY.md) and save its answer as critic/{sha}/critic-1.md. "
                f"Rounds used: {len(rounds)} of {MAX_ROUNDS}"]
    sheets = json.loads(text(D / "verify" / sha / "measures.json") or "{}").get("sheets", [])
    for i, c in enumerate(rounds[sha], 1):
        sc = {k.lower(): v for k, v in c.get("scores", {}).items()}
        for j in JURY:
            need(j in sc, f"critic-{i}: no score for '{j}'", e)
        cited = " ".join(c.get("cites", []))
        missing = [s for s in sheets if s not in cited]
        need(not missing, f"critic-{i} did not look at every sheet (missing {missing[:4]}{'...' if len(missing) > 4 else ''}): a jury that skipped pictures does not count", e)
    return e


def check_report(L, D):
    e = []
    for r in reqs(D):
        need(r["status"] in ("DONE", "ADAPTED", "NOT DONE", "OWNER"), f"{r['id']} has status '{r['status']}': every row ends as DONE, ADAPTED, NOT DONE or OWNER", e)
        if r["status"] in ("DONE", "ADAPTED"):
            need(len(r["evidence"]) > 5, f"{r['id']} is {r['status']} with no evidence (a file, a measure name or a sheet)", e)
    need((D / "REPORT.md").exists(), "REPORT.md: `rd.py report <slug>`", e)
    return e


CHECKS = {"order": check_order, "before": check_before, "strategy": check_strategy, "references": check_references,
          "ideas": check_ideas, "directions": check_directions, "pick": gate_check("pick"), "spec": check_spec,
          "hero": check_hero, "heropick": gate_check("heropick"), "build": check_build, "verify": check_verify,
          "critic": check_jury, "approve": gate_check("approve"), "report": check_report}


# ---------- pictures only this script took ----------

def fhash(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()[:16]


def manifest_bad(L, key, files):
    man = L.get("manifest", {}).get(key, {})
    bad = []
    for f in files:
        if f.exists() and man.get(f.name) != fhash(f):
            bad.append(f"{f.name} was not taken by `rd.py verify` (or was changed after): pictures made by hand are refused")
    return bad


def record_manifest(L, key, folder, pats=("*.jpg", "*.png")):
    L.setdefault("manifest", {})[key] = {f.name: fhash(f) for p in pats for f in sorted(folder.glob(p))}


# ---------- the owner's own words ----------

def norm(t):
    return re.sub(r"\s+", " ", t).strip().lower()


def owner_messages():
    """(epoch, text) of every message the owner typed: the hook's inbox and the session transcripts.
    Tool results, sub-agents, system reminders and pasted documents are not the owner typing."""
    out = []
    inbox = HOME / ".claude" / "owner-inbox.jsonl"
    files = ([inbox] if inbox.exists() else []) + sorted((HOME / ".claude" / "projects").glob("*/*.jsonl"))
    for f in files:
        for line in f.read_text(errors="ignore").splitlines():
            try:
                d = json.loads(line)
            except Exception:
                continue
            if f == inbox:
                t, ts = d.get("text", ""), d.get("at", "")
            else:
                if d.get("type") != "user" or d.get("isSidechain") or (d.get("origin") or {}).get("kind") != "human":
                    continue
                c = (d.get("message") or {}).get("content")
                t = c if isinstance(c, str) else " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text") if isinstance(c, list) else ""
                ts = d.get("timestamp", "")
            t = re.sub(r"<(system-reminder|pasted_content)\b.*?</\1[^>]*>", " ", t, flags=re.S)
            try:
                at = time.mktime(time.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S")) - time.timezone
            except Exception:
                continue
            if t.strip():
                out.append((at, t))
    return out


def stamp_for(L, D, gate):
    """What the owner was looking at: any change to it voids the answer."""
    if gate == "pick":
        f = D / "directions" / "directions-sheet.png"
    elif gate == "heropick":
        f = D / "hero" / "side-by-side.jpg"
    else:
        return "build:" + str(build_sha(L))
    return fhash(f) if f.exists() else None


def decisions(D):
    f = D / "owner_decision.json"
    return json.loads(f.read_text()) if f.exists() else []


def decision(L, D, gate):
    """The newest owner answer for a gate, only if owner_decision.json is the file this script wrote."""
    f = D / "owner_decision.json"
    if not f.exists() or L.get("owner_file") != fhash(f):
        return None
    ds = [d for d in decisions(D) if d["gate"] == gate]
    return ds[-1] if ds else None


def cmd_wait(slug, gate):
    L = load(slug); D = run_dir(slug)
    if gate not in GATES:
        die("gates: " + ", ".join(GATES))
    before = PHASES[PHASES.index(gate) - 1]
    if before not in L["passed"]:
        die(f"'{before}' has not passed: there is nothing to show the owner yet")
    st = stamp_for(L, D, gate)
    L.setdefault("waits", {})[gate] = {"at": time.time(), "stamp": st}
    save(L)
    print(f"WAITING FOR OWNER ({gate}). Send the pictures and any conflict with the site's own rules, then END YOUR TURN.\n"
          f"Do not call tools or agents. When the owner answers: rd.py owner {slug} {gate} <{'|'.join(GATES[gate])}> \"<their exact words>\"")


def cmd_owner(slug, gate, choice, quote):
    L = load(slug); D = run_dir(slug)
    choice = choice.lower()
    if gate not in GATES or choice not in GATES[gate]:
        die(f"usage: rd.py owner {slug} <{'|'.join(GATES)}> <choice> \"<exact words>\"; choices for {gate}: {', '.join(GATES.get(gate, []))}")
    w = L.get("waits", {}).get(gate)
    if not w:
        die(f"HUMAN_GATE: the pictures for '{gate}' were never sent (rd.py wait {slug} {gate})")
    q = norm(quote)
    if len(q) < 1:
        die("give the owner's exact words (a short answer must be quoted whole)")
    found = [(at, t) for at, t in owner_messages() if at >= w["at"] - 1 and q in norm(t) and (len(q) >= 12 or norm(t) == q)]
    if not found:
        die("HUMAN_GATE: FATAL. Those words were not typed by the owner after the pictures were sent. "
            "A pick by Claude, a juror or a sub-agent is refused. End your turn and wait for the owner.")
    if w.get("stamp") != stamp_for(L, D, gate):
        die("HUMAN_GATE: the pictures changed after they were sent. Send the new ones (rd.py wait) and wait again")
    rec = {"gate": gate, "choice": choice, "quote": quote.strip(), "at": time.time(), "typed_at": found[-1][0], "stamp": w.get("stamp")}
    ds = decisions(D) + [rec]
    (D / "owner_decision.json").write_text(json.dumps(ds, indent=1) + "\n")
    L["owner_file"] = fhash(D / "owner_decision.json")
    day = time.strftime("%Y-%m-%d")
    line = f"- {day} {slug} [{gate}] **{choice}**: \"{quote.strip()}\""
    if choice in ("none", "rejected"):
        n = len([d for d in ds if d["choice"] in ("none", "rejected")])
        if gate == "pick" or "direction" in q:
            rej = ROOT / "content/design/rejected"; rej.mkdir(parents=True, exist_ok=True)
            sheet = D / "directions" / "directions-sheet.png"
            if sheet.exists():
                (rej / f"{day}-{slug}-{n}.png").write_bytes(sheet.read_bytes()); line += f" (rejected sheet: content/design/rejected/{day}-{slug}-{n}.png)"
            if (D / "directions").exists():
                (D / "rejected").mkdir(exist_ok=True); (D / "directions").rename(D / "rejected" / str(n))
            for p in PHASES[PHASES.index("ideas"):]:
                L["passed"].pop(p, None)
            print("The owner rejected the directions. Ideas are reopened. Do not repaint the same three." +
                  (" Three rejections: ask the owner for ONE site or object they love and restart references from it." if n >= 3 else ""))
        else:
            for p in PHASES[PHASES.index("hero" if gate == "heropick" else "build"):]:
                L["passed"].pop(p, None)
            print(f"The owner rejected it. Fix what they named, then show them again.")
    tf = ROOT / "content/design/OWNER-TASTE.md"
    tf.parent.mkdir(parents=True, exist_ok=True)
    tf.write_text((tf.read_text() if tf.exists() else "# OWNER-TASTE\n\n## Decisions log\n").rstrip() + "\n" + line + "\n")
    save(L)
    print(f"recorded the owner's answer for '{gate}': {choice}. Logged in content/design/OWNER-TASTE.md.")


def verdict(L, D):
    """(word, detail). The only words allowed about the design. Only the owner's answer produces OWNER APPROVED."""
    d = decision(L, D, "approve")
    sha = build_sha(L)
    if d and d["choice"] == "approved" and d.get("stamp") == "build:" + str(sha):
        return "OWNER APPROVED", f"build {sha}: \"{d['quote']}\""
    if d and d["choice"] == "rejected" and d["at"] >= L.get("waits", {}).get("approve", {}).get("at", 0):
        return "REJECTED BY OWNER", f"\"{d['quote']}\""
    for g in ("approve", "heropick", "pick"):
        w = L.get("waits", {}).get(g); dd = decision(L, D, g)
        if w and (not dd or dd["at"] < w["at"]) and PHASES[PHASES.index(g) - 1] in L["passed"] and g not in L["passed"]:
            return "WAITING FOR OWNER", f"gate '{g}': the pictures are with the owner"
    return "NOT SHOWN YET", "the owner has not been shown a finished build"


# ---------- commands ----------

def cmd_start(slug, words):
    D = run_dir(slug)
    if (D / "LEDGER.json").exists() and json.loads((D / "LEDGER.json").read_text()).get("state") == "open":
        die(f"a redesign of '{slug}' is already open: rd.py status {slug}")
    for sub in ("before", "ideas", "directions", "hero", "verify", "critic"):
        (D / sub).mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y-%m-%d")
    (D / "ORDER.md").write_text(f"# The owner's order ({stamp}), word for word\n\n{words}\n")
    for name, body in (
        ("BRIEF.md", "# Brief\n\n## Subject and reader\n\n## Must keep\n(functions and promises that survive any look: safety, privacy, URLs, frozen words)\n\n## Must not\n\n## Conflicts settled\n(owner's newest words > the site's own stance > standing rules > old notes; one line each: what clashed, which won, how the loser was adapted)\n\n## Live state\n(what is live, from docs/STATUS.md; where the source is; any stranded branch)\n"),
        ("REQUIREMENTS.md", "# Requirements\n\nOne row for every separate thing in ORDER.md and every standing contract in BRIEF.md. Status ends as DONE, ADAPTED, NOT DONE or OWNER.\n\n| id | what | source | status | evidence |\n|---|---|---|---|---|\n| R1 |  |  | TODO |  |\n"),
    ):
        if not (D / name).exists():
            (D / name).write_text(body)
    L = {"slug": slug, "state": "open", "started": stamp, "passed": {}, "skills": [], "decisions": []}
    save(L)
    print(f"opened design/{slug}-rd/. The owner's words are saved in ORDER.md.\nNext: phase 0 in .claude/skills/redesign/SKILL.md, then `rd.py pass {slug} order`.")


def cmd_tools(slug):
    L = load(slug); D = run_dir(slug)
    t = {}
    for lib, pat in (("gsap", "tools/vendor/gsap*/gsap.min.js"), ("scrolltrigger", "tools/vendor/gsap*/ScrollTrigger.min.js"),
                     ("lenis", "tools/vendor/lenis*/*.js"), ("three", "tools/vendor/three*/*.js")):
        t["vendored:" + lib] = True if list(ROOT.glob(pat)) else f"missing from tools/vendor (it was vendored on 19 Dec 2026; restore it from git): {pat}"
    for s in IDEA_SKILLS + ["better-accessibility", "web-perf", "no-ai-slop"]:
        t["skill:" + s] = (ROOT / ".claude/skills" / s / "SKILL.md").exists() or f"missing: .claude/skills/{s}"
    r = subprocess.run(["node", "scripts/redesign/rd-shoot.mjs", "--probe"], cwd=ROOT, capture_output=True, text=True)
    t["browser"] = True if r.returncode == 0 else ("browser did not start: " + (r.stdout + r.stderr)[-200:])
    try:
        import PIL  # noqa: F401
        t["image library"] = True
    except Exception:
        t["image library"] = "PIL missing"
    (D / "TOOLS.json").write_text(json.dumps(t, indent=1) + "\n")
    bad = {k: v for k, v in t.items() if v is not True}
    L["tools_at"] = time.strftime("%Y-%m-%d %H:%M"); save(L)
    print("all tools present" if not bad else "MISSING (tell the owner in one sentence before going on):\n" + json.dumps(bad, indent=1))


def cmd_status(slug=None, short=False):
    slugs = [slug] if slug else [p.parent.name[:-3] for p in sorted((ROOT / "design").glob("*-rd/LEDGER.json"))]
    for s in slugs:
        L = load(s); D = run_dir(s)
        if L.get("state") != "open" and not slug:
            continue
        nxt = next((p for p in PHASES if p not in L["passed"]), None)
        sha = build_sha(L)
        stale = [p for p in ("verify", "critic") if p in L["passed"] and L["passed"][p].get("sha") != sha]
        word, detail = verdict(L, D)
        print(f"[redesign {s}] passed: {', '.join(L['passed']) or 'nothing'} | NEXT: {nxt or 'close'} | verdict: {word}" +
              (f" | CANCELLED by a later edit: {', '.join(stale)}" if stale else ""))
        if short:
            print(f"  Follow .claude/skills/redesign/SKILL.md phase '{nxt}'. Say done/verified/finished only as `rd.py report {s}` prints it.")
            continue
        print("  " + detail)
        if nxt:
            miss = CHECKS[nxt](L, D)
            print(f"  NOT DONE in phase '{nxt}':" if miss else f"  phase '{nxt}' is ready: rd.py pass {s} {nxt}")
            for m in miss:
                print("   - " + m)
        todo = [r for r in reqs(D) if r["status"] not in ("DONE", "ADAPTED", "OWNER")]
        if todo:
            print(f"  requirements not done ({len(todo)}): " + "; ".join(f"{r['id']} {r['what'][:50]}" for r in todo[:12]))


def cmd_pass(slug, phase):
    L = load(slug); D = run_dir(slug)
    if phase not in PHASES:
        die("phases: " + ", ".join(PHASES))
    for p in PHASES[:PHASES.index(phase)]:
        if p not in L["passed"]:
            die(f"phase '{p}' has not passed. No skipping ahead: rd.py status {slug}")
    sha = build_sha(L)
    for p in ("verify", "critic"):      # an edit after a check cancels the check
        if p in L["passed"] and L["passed"][p].get("sha") != sha and PHASES.index(phase) > PHASES.index(p):
            die(f"the build changed after '{p}' passed (was {L['passed'][p].get('sha')}, now {sha}). Run it again on this build")
    miss = CHECKS[phase](L, D)
    if miss:
        print(f"RD FAIL: phase '{phase}' is NOT done:")
        for m in miss:
            print(" - " + m)
        sys.exit(1)
    L["passed"][phase] = {"at": time.strftime("%Y-%m-%d %H:%M"), "sha": sha}
    save(L)
    nxt = next((p for p in PHASES if p not in L["passed"]), "close")
    print(f"phase '{phase}' PASSED (build {sha}). Next: {nxt}")
    if nxt in GATES:
        print(f"NEXT IS A HUMAN GATE: send the pictures, run `rd.py wait {slug} {nxt}`, END YOUR TURN.")
    if phase == "references":
        r = text(D / "REFERENCES.md")
        (ROOT / "content/design").mkdir(parents=True, exist_ok=True)
        (ROOT / "content/design/last-benchmarks.txt").write_text(f"{slug}:{L['started']}\t" + "|".join(sorted(x.strip().lower() for x in re.findall(r"^### (.+)$", r, re.M))) + "\n")


def cmd_skill(slug, name, note):
    L = load(slug)
    if len(note) < 30:
        die("say what the skill returned (30+ characters). Reading its file is not running it")
    L["skills"].append({"name": name, "at": time.strftime("%Y-%m-%d %H:%M"), "returned": note}); save(L)
    print(f"logged {name}")


def cmd_set(slug, pairs):
    L = load(slug)
    for p in pairs:
        k, v = p.split("=", 1)
        L[k] = v.split(",") if k == "pages" else v
    save(L); print("set:", ", ".join(pairs))


def cmd_decide(slug, line):
    L = load(slug); L["decisions"].append(line); save(L); print("recorded")


HERO_JS = """
const { createRequire } = require('module'); const { chromium } = require('playwright');
(async () => { const [file, out] = process.argv.slice(2); const b = await chromium.launch();
  for (const [n, vp] of [['phone', { width: 390, height: 844 }], ['desk', { width: 1440, height: 900 }]]) {
    const c = await b.newContext({ viewport: vp, deviceScaleFactor: n === 'phone' ? 2 : 1 }); const p = await c.newPage();
    const ext = []; p.on('request', (r) => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) ext.push(r.url()); });
    const errs = []; p.on('pageerror', (e) => errs.push(e.message));
    const t0 = Date.now(); await p.goto('file://' + file, { waitUntil: 'domcontentloaded' });
    const textAt = await p.evaluate(() => document.body.innerText.trim().length); const ms = Date.now() - t0;
    await p.waitForTimeout(1200); await p.screenshot({ path: out + '/hero-' + n + '.png' });
    require('fs').writeFileSync(out + '/hero-' + n + '.json', JSON.stringify({ external: ext, errors: errs, text_chars_at_dom_ready: textAt, dom_ready_ms: ms }));
    await c.close(); }
  await b.close(); })();
"""


def cmd_verify(slug, extra):
    L = load(slug); D = run_dir(slug)
    mode = next((m for m in ("--before", "--directions", "--hero") if m in extra), "--build")
    if mode == "--hero":
        from PIL import Image
        h = D / "hero"
        if not (h / "index.html").exists() or not (h / "reference.jpg").exists():
            die("hero/index.html and hero/reference.jpg first")
        js = h / ".shoot.cjs"; js.write_text(HERO_JS)
        r = subprocess.run(["node", str(js), str((h / "index.html").resolve()), str(h.resolve())], cwd=HERE / "scripts" / "redesign"); js.unlink()
        if r.returncode:
            die("the hero did not load in the browser")
        fails = []
        for n in ("phone", "desk"):
            m = json.loads((h / f"hero-{n}.json").read_text())
            if m["external"]: fails.append(f"{n}: asks another server for {m['external'][:3]}")
            if m["errors"]: fails.append(f"{n}: script error {m['errors'][0]}")
            if not m["text_chars_at_dom_ready"]: fails.append(f"{n}: no readable text before scripts ran (standard 2: instant reading)")
        sr = subprocess.run(["node", str(HERE / "scripts/redesign/standards.mjs"), "file://" + str((h / "index.html").resolve()), str(h / "standards")], cwd=ROOT, capture_output=True, text=True)
        try:
            for x in json.loads((h / "standards" / "standards.json").read_text())["results"]:
                if x["result"] == "FAIL" and x["std"] in (1, 2): fails.append(f"standard {x['std']}: {x['what']} -- {x['detail']}")
                elif x["result"] != "PASS": print(f"note (standard {x['std']}, must pass by the build): {x['what']}")
        except Exception:
            fails.append("standards check did not run: " + (sr.stdout + sr.stderr)[-300:])
        for b in craft_lint(text(h / "index.html")) + negatives_bad(slug, text(h / "index.html")):
            fails.append(b)
        gd = h / "gates"      # the owner's lock-down: the hero is checked by design-gates.mjs (and its pixel checks) before it is shown
        gr = subprocess.run(["node", str(HERE / "scripts/design-gates.mjs"), "file://" + str((h / "index.html").resolve()), str(gd),
                             "--profiles", "phone-light,phone-dark,phone-reduced", "--max", "4"], cwd=ROOT, capture_output=True, text=True)
        if gr.returncode != 0:
            fails.append("design-gates.mjs failed on the hero (read " + str(gd / "report.json") + "): " + (gr.stdout + gr.stderr)[-300:])
        ref = Image.open(h / "reference.jpg").convert("RGB"); mine = Image.open(h / "hero-phone.png").convert("RGB")
        H = 1200; ims = [im.resize((int(im.width * H / im.height), H)) for im in (ref, mine)]
        sheet = Image.new("RGB", (ims[0].width + ims[1].width + 60, H + 40), (128, 128, 128))
        sheet.paste(ims[0], (20, 20)); sheet.paste(ims[1], (ims[0].width + 40, 20)); sheet.save(h / "side-by-side.jpg", quality=88)
        record_manifest(L, "hero", h, ("side-by-side.jpg",)); save(L)
        print("hero/side-by-side.jpg written (reference left, ours right). OPEN IT with the Read tool before anything else.")
        for f in fails: print("HERO FLOOR FAILED: " + f)
        sys.exit(1 if fails else 0)
    if mode == "--build":
        sha = build_sha(L) or die("no build yet")
        out = D / "verify" / sha
    else:
        sha, out = "-", (D / "before" if mode == "--before" else D / "directions")
    cfg = {"mode": mode[2:], "root": str(ROOT), "site": L.get("out") if mode == "--build" else L.get("live_dir", L.get("out")),
           "base": L.get("base", "/" + slug), "pages": L.get("pages", ["index.html"]), "out": str(out), "sha": sha,
           "siblings": L.get("siblings", "").split(",") if L.get("siblings") else [], "floors": L.get("floors", {}),
           "min_text": int(L.get("min_text", 14)), "budget_kb": int(L.get("budget_kb", 800))}
    out.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["node", str(HERE / "scripts/redesign/rd-shoot.mjs"), json.dumps(cfg)], cwd=ROOT)
    if mode == "--directions" and (out / "sheet.jpg").exists():
        from PIL import Image, ImageDraw
        sh = Image.open(out / "sheet.jpg").convert("RGB"); fl = floor_shots(D)
        if fl:
            cw = sh.width // 6; ims = []
            for f in fl:
                im = Image.open(f).convert("RGB"); ims.append(im.resize((cw - 20, int(im.height * (cw - 20) / im.width))).crop((0, 0, cw - 20, sh.height - 60)))
            new = Image.new("RGB", (sh.width, sh.height * 2), (128, 128, 128)); new.paste(sh, (0, 0))
            dr = ImageDraw.Draw(new); dr.text((12, sh.height + 8), "THE FLOOR: the measured benchmarks (references/benchmarks). Every direction must hold up beside these.", fill=(255, 255, 255))
            for i, im in enumerate(ims):
                new.paste(im, (10 + i * cw, sh.height + 40)); dr.text((10 + i * cw, sh.height + 26), fl[i].parent.name, fill=(255, 255, 255))
            sh = new
        sh.save(out / "directions-sheet.png")
        record_manifest(L, "directions", out, ("directions-sheet.png",))
    elif mode == "--before":
        record_manifest(L, "before", out, ("*.jpg",))
    else:
        record_manifest(L, "build:" + sha, out, ("*.jpg",))
    save(L)
    sys.exit(r.returncode)


def cmd_gates(slug, url, click=None):
    L = load(slug); D = run_dir(slug)
    sha = build_sha(L) or die("no build yet")
    out = D / "verify" / sha / "gates"; out.mkdir(parents=True, exist_ok=True)
    runs = [["node", str(HERE / "scripts/design-gates.mjs"), url, str(out), "--profiles", "phone-light,phone-dark,phone-reduced,desktop-light"] + (["--click", click] if click else [])]
    if L.get("kind") == "scroll-film":
        runs.append(["sh", str(HERE / "scripts/film-gate.sh"), url] + ([click] if click else []))
    runs.append(["node", str(HERE / "scripts/redesign/standards.mjs"), url, str(out / "standards")])   # the four permanent standards
    ok, log = True, []
    for cmd in runs:
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        log.append("$ " + " ".join(cmd[:3]) + f"\nexit {r.returncode}\n" + (r.stdout + r.stderr)[-3000:]); ok = ok and r.returncode == 0
    (out / "gates.txt").write_text("\n\n".join(log))
    L.setdefault("gates", {})[sha] = {"ok": ok, "at": time.strftime("%Y-%m-%d %H:%M"), "url": url}; save(L)
    print(("GATES PASS" if ok else "GATES FAIL") + f" on build {sha}. Output: {out / 'gates.txt'}")
    sys.exit(0 if ok else 1)


def cmd_build(slug):
    """Staging build. Refused until the owner approved the hero. Never writes into a live folder, never edits the engine."""
    L = load(slug)
    for p in PHASES[:PHASES.index("build")]:
        if p not in L["passed"]:
            die(f"HUMAN_GATE: FATAL. '{p}' has not passed, so nothing may be built" + (" (the owner has not answered)" if p in GATES else ""))
    out = L.get("out") or die("set the staging folder: rd.py set <slug> out=design/<slug>-rd/site")
    if out.split("/")[0] in ("library", "hub", "workshop", "instruments", "other"):
        die(f"'{out}' is a live folder. Stage the build under design/{slug}-rd/")
    if L.get("kind") == "book" and L.get("skin"):
        import importlib.util
        spec = importlib.util.spec_from_file_location("build_book", HERE / "scripts/book/build_book.py"); bb = importlib.util.module_from_spec(spec); spec.loader.exec_module(bb)
        class J:      # the engine reads book.json with json.loads; hand it the staging skin and folder without editing the engine
            def __getattr__(self, k): return getattr(json, k)
            def loads(self, t, *a, **k):
                d = json.loads(t, *a, **k)
                if isinstance(d, dict) and "build" in d:
                    d["build"] = dict(d["build"], skin=L["skin"], out=out)
                return d
        bb.json = J(); bb.main([L.get("book", slug)])
    elif L.get("build"):
        r = subprocess.run(L["build"], shell=True, cwd=ROOT)
        if r.returncode: die("the build command failed")
    else:
        die("set build=\"<command>\" or, for a book, skin=design/<slug>-rd/skin.py")
    print(f"built into {out} (build {build_sha(L)}). Live folders untouched.")


def cmd_deploy_ok(slug):
    L = load(slug); D = run_dir(slug)
    w, d = verdict(L, D)
    if w != "OWNER APPROVED":
        die(f"HUMAN_GATE: FATAL. Not approved by the owner ({w}: {d}). Do not deploy.")
    print(f"OWNER APPROVED: {d}. Deploying still needs the owner's words 'deploy {slug}'.")


def cmd_report(slug):
    L = load(slug); D = run_dir(slug)
    sha = build_sha(L)
    word, detail = verdict(L, D)
    R = reqs(D)
    notdone = [r for r in R if r["status"] not in ("DONE", "ADAPTED")]
    M = json.loads(text(D / "verify" / str(sha) / "measures.json") or "{}")
    rounds = jury_rounds(D)
    o = [f"# Redesign report: {slug} (build {sha}, {time.strftime('%Y-%m-%d %H:%M')})", "",
         "Printed by `scripts/redesign/rd.py report` from the ledger. Nothing in it is typed by hand.", "",
         "## NOT done", ""]
    if word != "OWNER APPROVED":
        o.append(f"- **The design is {word}.** {detail}")
    if L.get("text_except"):
        o.append(f"- Words changed on purpose on: {L['text_except']} (every other page is word-for-word the same)")
    unpassed = [p for p in PHASES[:-1] if p not in L["passed"] or (p in ("verify", "critic") and L["passed"][p].get("sha") != sha)]
    if unpassed:
        o.append("- Phases not passed on this build: " + ", ".join(unpassed))
    o += [f"- {r['id']} {r['what']} ({r['status']}{': ' + r['evidence'] if r['evidence'] else ''})" for r in notdone]
    o.append("- **Not live.** Nothing was deployed. It goes live only when you say \"deploy " + slug + "\".")
    o += ["", "## Verdict", "", f"**{word}**: {detail}", ""]
    if sha in rounds:
        o += ["| category | " + " | ".join(f"critic {i}" for i in range(1, len(rounds[sha]) + 1)) + " |", "|---|" + "---|" * len(rounds[sha])]
        for j in JURY:
            o.append(f"| {j} | " + " | ".join(str({k.lower(): v for k, v in c.get('scores', {}).items()}.get(j, '-')) for c in rounds[sha]) + " |")
        tt = [f"- {k}: {v}" for c in rounds[sha] for k, v in c.get("to_ten", {}).items()]
        if tt:
            o += ["", "Faults the critic still lists:", ""] + tt
    hist = [(s, min(v for c in cs for v in c.get("scores", {}).values())) for s, cs in rounds.items()]
    if len(hist) > 1:
        o += ["", "Critic rounds (build, lowest score): " + ", ".join(f"{s} {m}" for s, m in hist)]
    o += ["", "## Measured on this build", ""]
    if M:
        o += [f"- {k}: {v}" for k, v in M.get("summary", {}).items()]
        o += [f"- FAILED: {f}" for f in M.get("fails", [])] or ["- every floor passed"]
        o.append(f"- pictures: design/{slug}-rd/verify/{sha}/ ({len(M.get('sheets', []))} sheets)")
    else:
        o.append("- NOT MEASURED: this build has no verify run")
    o += ["", "## What you asked for, row by row", "", "| id | what | status | evidence |", "|---|---|---|---|"]
    o += [f"| {r['id']} | {r['what']} | {r['status']} | {r['evidence']} |" for r in R]
    o += ["", "## What you said at each gate", ""] + ([f"- {x['gate']}: {x['choice']}: \"{x['quote']}\"" for x in decisions(D)] or ["- nothing yet"])
    o += ["", "## Decisions made for you (say the word to reverse any)", ""] + ([f"- {d}" for d in L["decisions"]] or ["- none"])
    o += ["", "## Skills that ran, and what each gave", ""] + [f"- {s['name']} ({s['at']}): {s['returned']}" for s in L["skills"]]
    pc = text(D / "PHONE-CARD.md").strip()
    o += ["", "## Only you can check these (on your phone)", "", pc or "- (none written)"]
    (D / "REPORT.md").write_text("\n".join(o) + "\n")
    print("\n".join(o[:60]))
    print(f"\n(full report: design/{slug}-rd/REPORT.md)")


def main(a):
    if not a:
        print(__doc__); return
    c = a[0]
    if c == "start": cmd_start(a[1], a[2])
    elif c == "tools": cmd_tools(a[1])
    elif c == "status": cmd_status(next((x for x in a[1:] if not x.startswith("--")), None), "--short" in a)
    elif c == "pass": cmd_pass(a[1], a[2])
    elif c == "skill": cmd_skill(a[1], a[2], a[3])
    elif c == "set": cmd_set(a[1], a[2:])
    elif c == "decide": cmd_decide(a[1], a[2])
    elif c == "wait": cmd_wait(a[1], a[2])
    elif c == "owner": cmd_owner(a[1], a[2], a[3], a[4])
    elif c == "build": cmd_build(a[1])
    elif c == "gates": cmd_gates(a[1], a[2], a[3] if len(a) > 3 else None)
    elif c == "deploy-ok": cmd_deploy_ok(a[1])
    elif c == "sha": print(build_sha(load(a[1])))
    elif c == "sheethash": print(fhash(run_dir(a[1]) / "directions" / "directions-sheet.png"))
    elif c == "lint": [print(f"{f}: " + ("; ".join(craft_lint(text(Path(f)))) or "craft floor clean")) for f in a[1:]]
    elif c == "verify": cmd_verify(a[1], a[2:])
    elif c == "report": cmd_report(a[1])
    elif c == "close":
        L = load(a[1]); L["state"] = "closed"; save(L); print("closed")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
