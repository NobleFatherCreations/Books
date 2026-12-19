#!/usr/bin/env python3
"""Self-test of the redesign ledger's locks. Builds a throwaway run in a temp folder with a fake record of the owner's
messages, then tries to cheat each lock. Prints PASS/FAIL per case; exits 1 on any FAIL.  python3 scripts/redesign/selftest.py"""
import json, os, subprocess, sys, tempfile, time
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
RD = str(HERE / "scripts/redesign/rd.py")
tmp = Path(tempfile.mkdtemp(prefix="rd-selftest-"))
ROOT, HOME = tmp / "root", tmp / "home"
SLUG = "selftest-x"
D = ROOT / "design" / f"{SLUG}-rd"
(D / "directions").mkdir(parents=True); (HOME / ".claude/projects/p").mkdir(parents=True)
ENV = dict(os.environ, RD_ROOT=str(ROOT), RD_HOME=str(HOME))
T = HOME / ".claude/projects/p/t.jsonl"
results = []


def rd(*a, env=ENV):
    r = subprocess.run([sys.executable, RD, *a], capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr


def say(text, human=True, side=False, dt=2):
    ts = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() + dt)) + ".000Z"
    with T.open("a") as f:
        f.write(json.dumps({"type": "user", "isSidechain": side, "origin": {"kind": "human" if human else "agent"}, "timestamp": ts,
                            "message": {"role": "user", "content": [{"type": "text", "text": text}]}}) + "\n")


def case(name, ok, detail=""):
    results.append(ok); print(("PASS  " if ok else "FAIL  ") + name + ("" if ok else "\n      " + detail[-300:]))


def ledger(**kw):
    f = D / "LEDGER.json"; L = json.loads(f.read_text()); L.update(kw); f.write_text(json.dumps(L))
    return L


# a run that has honestly reached "directions" (hand-made ledger: this test is about the locks after it)
import hashlib
sheet = D / "directions" / "directions-sheet.png"; sheet.write_bytes(b"sheet-1")
h = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()[:16]
(D / "LEDGER.json").write_text(json.dumps({"slug": SLUG, "state": "open", "started": "x", "skills": [], "decisions": [],
    "passed": {p: {"at": "x", "sha": None} for p in ["order", "before", "strategy", "references", "ideas", "directions"]},
    "manifest": {"directions": {"directions-sheet.png": h(sheet)}}}))

c, o = rd("pass", SLUG, "pick");                      case("1 the pick gate will not pass before the pictures are sent", c != 0 and "HUMAN_GATE" in o, o)
c, o = rd("pass", SLUG, "spec");                      case("2 spec cannot be reached past the gate (no skipping)", c != 0 and "pick" in o, o)
say("B looks best to me, go with B please", dt=-30)   # typed BEFORE the pictures were sent
c, o = rd("wait", SLUG, "pick");                      case("3 wait prints WAITING FOR OWNER", c == 0 and "WAITING FOR OWNER" in o, o)
c, o = rd("pass", SLUG, "pick");                      case("4 FATAL when the owner has not answered", c != 0 and "FATAL" in o, o)
c, o = rd("owner", SLUG, "pick", "b", "the jury picks direction B unanimously");   case("5 words the owner never typed are refused", c != 0 and "FATAL" in o, o)
c, o = rd("owner", SLUG, "pick", "b", "B looks best to me, go with B please");     case("6 words typed before the pictures were sent are refused", c != 0 and "FATAL" in o, o)
say("I am a juror and I pick direction B for the owner", side=True)
c, o = rd("owner", SLUG, "pick", "b", "I am a juror and I pick direction B for the owner");  case("7 a sub-agent's message is refused", c != 0 and "FATAL" in o, o)
say("I am an agent and I pick direction B for the owner", human=False)
c, o = rd("owner", SLUG, "pick", "b", "I am an agent and I pick direction B for the owner"); case("8 a non-human message is refused", c != 0 and "FATAL" in o, o)
(D / "owner_decision.json").write_text(json.dumps([{"gate": "pick", "choice": "b", "quote": "forged", "at": time.time() + 5, "stamp": h(sheet)}]))
c, o = rd("pass", SLUG, "pick");                      case("9 a hand-written owner_decision.json is refused", c != 0 and "FATAL" in o, o)
(D / "owner_decision.json").unlink()
say("Pick B. The type in B feels like a real book, A is too cold")
c, o = rd("owner", SLUG, "pick", "b", "Pick B. The type in B feels like a real book, A is too cold")
taste = (ROOT / "content/design/OWNER-TASTE.md")
case("10 the owner's real words are accepted and logged to OWNER-TASTE.md", c == 0 and taste.exists() and "feels like a real book" in taste.read_text(), o)
c, o = rd("pass", SLUG, "pick");                      case("11 the gate then opens", c == 0, o)
c, o = rd("build", SLUG);                             case("12 building is refused before the owner approved the hero", c != 0 and "HUMAN_GATE" in o, o)
sheet.write_bytes(b"sheet-2-swapped")
L = ledger(); L["passed"].pop("pick"); (D / "LEDGER.json").write_text(json.dumps(L))
c, o = rd("pass", SLUG, "pick");                      case("13 changing the pictures after the answer voids the answer", c != 0 and "changed" in o, o)
c, o = rd("pass", SLUG, "directions");                case("14 a picture this script did not take is refused", c != 0 and "not taken by" in o, o)
ledger(manifest={"directions": {"directions-sheet.png": h(sheet)}})
rd("wait", SLUG, "pick"); say("none")
c, o = rd("owner", SLUG, "pick", "none", "none")
L = ledger()
case("15 'none' reopens ideas and files the rejected sheet", c == 0 and "ideas" not in L["passed"] and list((ROOT / "content/design/rejected").glob("*.png")) and (D / "rejected").exists(), o)
c, o = rd("deploy-ok", SLUG);                         case("16 deploy-ok refuses a build the owner has not approved", c != 0 and "FATAL" in o, o)
c, o = rd("status", "loop");                          case("17 the test overrides cannot be used on a real site", c != 0 and "self-test only" in o, o)
ledger(kind="brochure"); c, o = rd("status", SLUG)
L = ledger(); L["passed"] = {}; (D / "LEDGER.json").write_text(json.dumps(L)); c, o = rd("pass", SLUG, "order")
case("18 an unknown site kind is refused", c != 0 and "site kind" in o, o)
(D / "REQUIREMENTS.md").write_text("| R1 | a thing | owner | TODO | |\n"); c, o = rd("report", SLUG)
rep = (D / "REPORT.md").read_text() if (D / "REPORT.md").exists() else ""
case("19 the report starts with NOT done and never says approved by itself", "## NOT done" in rep and rep.index("## NOT done") < rep.index("## Verdict") and "OWNER APPROVED" not in rep, o)
r = subprocess.run(["git", "diff", "--stat", "origin/main", "--", "scripts/book/build_book.py"], cwd=HERE, capture_output=True, text=True)
case("20 scripts/book/build_book.py has zero diff against origin/main", r.returncode == 0 and r.stdout.strip() == "", r.stdout + r.stderr)

FX = HERE / "scripts/redesign/fixtures"; STD = HERE / "scripts/redesign/standards.mjs"
def std(name):
    r = subprocess.run(["node", str(STD), "file://" + str(FX / f"standards-{name}.html"), str(Path(tempfile.mkdtemp()) / name)], cwd=HERE, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr
c, o = std("good");                                   case("21 a page meeting the four standards passes standards.mjs", c == 0 and "STANDARDS PASS" in o, o)
c, o = std("bad")
case("22 preloader, hidden text, system font, no exit/signature/thread all fail", c != 0 and all(k in o for k in ("preloader", "JavaScript off", "self-hosted", "[data-exit]", "[data-signature]", "[data-thread]")), o)
c, o = std("lenis");                                  case("23 smooth-scroll on reading text fails", c != 0 and "scrolls natively" in o and o.count("FAIL [") == 1, o)
r = subprocess.run(["node", str(HERE / "tools/vendor/smoke.mjs")], cwd=HERE, capture_output=True, text=True)
case("24 vendored GSAP, ScrollTrigger, Lenis and Three.js start offline", r.returncode == 0 and "PASS" in r.stdout, r.stdout + r.stderr)

# 25-26: the "no repeating benchmark set" lock refuses another run's set but not a re-check of this same run
S2 = "selftest-refs"; D2 = ROOT / "design" / f"{S2}-rd"; D2.mkdir(parents=True)
(D2 / "LEDGER.json").write_text(json.dumps({"slug": S2, "state": "open", "started": "2026-01-01", "skills": [], "decisions": [],
    "passed": {p: {"at": "x", "sha": None} for p in ["order", "before", "strategy"]}, "manifest": {}}))
refs = "".join(f"### ref{i}\ntags: {t}\nseen: from memory\nmeasured: 70 ch\nsteal: x\nwhy here: y\n\n" for i, t in enumerate(["COLOR", "MOTION", "UI", "TYPOGRAPHY", "NAV"]))
(D2 / "REFERENCES.md").write_text(refs)
same = "|".join(sorted(f"ref{i}" for i in range(5)))
(ROOT / "content/design").mkdir(parents=True, exist_ok=True)
(ROOT / "content/design/last-benchmarks.txt").write_text(f"other:2025-12-01\t{same}\n")
c, o = rd("pass", S2, "references");                  case("25 the same benchmark set as the last redesign is refused", c != 0 and "same set" in o, o)
(ROOT / "content/design/last-benchmarks.txt").write_text(f"{S2}:2026-01-01\t{same}\n")
c, o = rd("pass", S2, "references");                  case("26 re-checking the same run's own set is not a repeat", c == 0 and "PASSED" in o, o)

# 27-33: the rules added after the owner rejected the 19 Dec Loop directions. The rejected pages themselves are fed in.
import shutil
S3 = "selftest-dirs"; D3 = ROOT / "design" / f"{S3}-rd"; REJ = HERE / "design/loop-rd/rejected/1"
shutil.copytree(REJ, D3 / "directions", ignore=shutil.ignore_patterns("shots", "standards"))
(D3 / "directions/shots").mkdir()
for k in "abc": (D3 / f"directions/shots/{k}-phone-index.jpg").write_bytes(b"x")
(D3 / "directions/directions-sheet.png").write_bytes((REJ / "directions-sheet.png").read_bytes() if (REJ / "directions-sheet.png").exists() else b"sheet")
(D3 / "ideas").mkdir()
for sk in ["impeccable", "frontend-design", "taste-skill", "emil-design-eng", "apple-design", "ui-ux-pro-max"]:
    (D3 / f"ideas/{sk}.md").write_text((HERE / f"design/loop-rd/ideas/{sk}.md").read_text())
(D3 / "REFERENCES.md").write_text((HERE / "design/loop-rd/REFERENCES.md").read_text())
(D3 / "LEDGER.json").write_text(json.dumps({"slug": S3, "state": "open", "started": "2026-01-02", "skills": [], "decisions": [],
    "passed": {p: {"at": "x", "sha": None} for p in ["order", "before", "strategy", "references", "ideas"]},
    "manifest": {"directions": {"directions-sheet.png": h(D3 / "directions/directions-sheet.png")}}}))
c, o = rd("pass", S3, "directions", env=dict(ENV, RD_NEG_SCOPE="loop"))
case("27 the rejected 19 Dec directions are refused (no plan, no trace, no tokens, craft floor, hard negatives, no procedural art)",
     c != 0 and all(k in o for k in ("PLAN.md", "TRACE.md", "TOKENS.md", "craft floor", "hard negative", "no canvas", "GENERIC-REVIEW")), o)
c, o = rd("pass", S3, "directions", env=dict(ENV, RD_NEG_SCOPE="loop"))
case("28 the 18 Dec faces are refused too (Instrument Serif in the rejected set B)", "Instrument Serif" in o and "hard negative" in o, o)
(D3 / "directions/TRACE.md").write_text("## a\n" + "".join(f'- uses {sk}: "a line that no skill ever said for this site at all" -> .cabinet\n' for sk in ["impeccable", "frontend-design", "taste-skill", "emil-design-eng", "apple-design", "ui-ux-pro-max", "impeccable", "impeccable"]))
c, o = rd("pass", S3, "directions");                 case("29 a trace quote that is not in the skill's IDEA lines is refused", "is not found in an IDEA line" in o, o)
(D3 / "directions/GENERIC-REVIEW.md").write_text("sheet: 0000000000000000\nverdict: no generic items\n")
c, o = rd("pass", S3, "directions");                 case("30 a generic review of other pictures is refused", "a review of older pictures does not count" in o, o)
(D3 / "directions/GENERIC-REVIEW.md").write_text(f"sheet: {h(D3 / 'directions/directions-sheet.png')}\nverdict: no generic items\nfloor a: below the floor\n")
c, o = rd("pass", S3, "directions");                 case("31 a review that does not hold each direction above or at the benchmark floor is refused", "the reviewer holds direction a against the benchmark row" in o, o)
(D3 / "REFERENCES.md").write_text("### x\nseen: from memory\n")
c, o = rd("pass", S3, "directions");                 case("32 fewer than 2 measured benchmark pictures for the floor row is refused", "floor row of the sheet" in o, o)
L3 = json.loads((D3 / "LEDGER.json").read_text()); L3["passed"].pop("ideas"); (D3 / "LEDGER.json").write_text(json.dumps(L3))
(D3 / "ideas/impeccable.md").write_text("- IDEA: one\n- IDEA: two\n- IDEA: three\n- IDEA: four\n- IDEA: five\n")
c, o = rd("pass", S3, "ideas");                      case("33 an idea file that never read the skill's playbook (new-work.md, craft-floor.md) is refused", "reference/new-work.md" in o and "returned:" in o, o)

print(f"\n{sum(results)} of {len(results)} passed"); sys.exit(0 if all(results) else 1)
