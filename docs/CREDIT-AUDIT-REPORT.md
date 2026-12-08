> **Work items from this report now live in `docs/OPEN-ITEMS.md`** (Plan step 3 and the Credits line under each site). This report stays as the evidence.

# Credit audit: every book (2026-12-06)

Prompted by Dr Lisa A. Fontes: "perspecticide" was used without crediting Evan Stark. Owner rule: a coined term,
named framework or named finding is credited, visibly, where readers meet it. The Pattern Decoder was fixed first
(v21/v22: a source line under every one of its 367 tactics). This report covers every other book and tool.

**How it was checked.** `python3 scripts/credit-scan.py` reads the live copy of each book, including chapter text
held inside page scripts, minus the shared HOUSE menu. It looks for about 200 coined terms, each paired with the
person or work behind it, and checks whether that name appears within ~900 characters of each use. The full
term-by-term table, with an example sentence for every problem, is in `docs/CREDIT-SCAN.md`.

- **Tier A** = specialist coined terms (perspecticide, DARVO, forced teaming, sealioning, BITE model...). These must
  be credited where used. This is the kind of term Dr Fontes caught.
- **Tier B** = coined terms that are now everyday English (gaslighting, burnout, cognitive dissonance, love bombing).
  Credit once per book is good practice; not a must at every use.

Limits: an automated scan. "Credited" means the name appears nearby, and a common surname could match by chance. Use
counts are inflated where a tactic list or page metadata repeats on every page. The fixes still need a human eye.

## Status by book

| Book | Status | Tier A terms not credited where used | Tier B (credit once) |
|---|---|---|---|
| The Fractal | RED | 46 | 33 |
| Fractal² | RED | 39 | 23 |
| The Sovereign Divine Feminine | RED | 21 | 15 |
| The Festie Codex | AMBER | 14 (several partly credited) | 22 |
| The Festie Bible | RED | 10 | 13 |
| The Sacred Divide | RED | 9 (each repeats on every one of its 35 pages) | 17 |
| Playground Protectors | RED | 6 (incl. its core phrase "tricky people") | 6 |
| The Fracture | AMBER | 6 | 14 |
| The Loop | AMBER | 3 | 7 |
| The Weighing | AMBER | 2 | 6 |
| The Long After | AMBER | 1 (coercive control) | 0 |
| The Silence | AMBER | 1 (coercive control) | 0 |
| At Will | AMBER | 1 (coercive control) | 1 |
| The Repair | AMBER | 1 (coercive control) | 1 |
| The Slow Take | GREEN | 0 | 2 |
| The Root | GREEN | 0 | 0 |
| The Listening Room | GREEN | 0 | 1 |
| The Pattern Decoder | DONE | 0 (all 367 credited, build gate) | 0 |

## What needs fixing, book by book

**The Fractal and Fractal².** Both carry the Decoder's tactic list (tactic pages, sector lists, "Tactic · Confuse" index
rows), so most of their gaps are Decoder terms: perspecticide, DARVO, coercive control, forced teaming, future faking,
sealioning, motte-and-bailey, Kafka trapping, gish gallop, firehose of falsehood, whataboutism, tone policing,
concern trolling, breadcrumbing, context collapse, coerced debt, maternal gatekeeping, computational propaganda, pig
butchering, foot-in-the-door, door-in-the-face, learned helplessness, double bind, Lifton's terms, moral disengagement,
moral licensing, parentification, ambient abuse. Prose terms too: moral injury, Stockholm syndrome, broken windows,
cultural capital, theory of mind, "the body keeps the score". **Fix:** the Fractal generators read the Decoder's
credit register (`content/decoder-v20/attributions.tsv`) and print the same Source line on each tactic page;
prose terms get an inline credit.

**The Sovereign Divine Feminine.** DARVO, coercive control, forced teaming, double bind, BITE model, thought-stopping
clichés and loaded language (Lifton), window of tolerance, fawn response, context collapse, parentification, spiritual
abuse, moral licensing, grey rock, future faking, sealioning, whataboutism, tone policing, maternal gatekeeping,
repair attempts (Gottman). None of the originators (Stark, Freyd, de Becker, Hassan, Lifton, Siegel, Walker...) is
named anywhere in the book.

**The Sacred Divide.** Every faith page carries the same 25-tactic grid. Inside it, DARVO, double bind, learned
helplessness, manufactured consent and future faking have no credit, and coercive control appears in the page
metadata. **Fix:** one template change, a credit line under each grid item, fixes all 35 pages at once.

**The Festie Bible.** Coercive control, forced teaming, BITE model, bystander effect, radical acceptance (Linehan),
PLUR, epistemic injustice (Fricker), culture of silence, future faking, tone policing. Pass 2 also flagged "founder
syndrome" and "serotonin syndrome" (medical; usually fine uncredited).

**The Festie Codex.** It is partly credited already (it has a methodology note). Still needed: DARVO, post-traumatic
growth (Tedeschi and Calhoun), fundamental attribution error (Ross), anchoring (Tversky and Kahneman), spiritual
abuse, PLUR, moral licensing, breadcrumbing, concern trolling, and Lifton's terms on some pages. Pass 2 flagged
present bias, the sunk cost fallacy and the planning fallacy (Kahneman and Tversky), and the halo effect (Thorndike).

**Playground Protectors.** "Tricky people" is used 125 times. The phrase is widely credited to Pattie Fitzgerald
(Safely Ever After); **verify before crediting.** Also: "name it to tame it" (Daniel Siegel), BITE model (Steven
Hassan), bystander effect (Darley and Latané), negging. The grown-up corners are the natural place for these credits.

**The Fracture.** Coercive control, DARVO (partly credited), moral injury (Jonathan Shay), the second shift (Arlie
Hochschild), default mode network (Marcus Raichle), attention economy (credited elsewhere in the book, not where used).

**The Loop.** Coercive control, attention economy, digital minimalism (Cal Newport). The Tier B list includes dark
patterns (Brignull), infinite scroll (Raskin), filter bubble (Pariser) and intermittent reinforcement (Skinner). For a
book about the attention machine these are worth crediting.

**The Weighing.** DARVO and coercive control appear in its list of power words. A one-line credit fixes it.

**The Long After, The Silence, At Will, The Repair.** Each uses "coercive control" without naming Evan Stark. One
credit at first use, plus a line in the colophon, fixes each.

**The Slow Take, The Root, The Listening Room.** Nothing at Tier A. The Slow Take could credit "undue influence" once.

## Recommended way to fix it, so it cannot happen again

1. **One site-wide credit register.** Merge the Decoder register and the scan's term list into one file. The scan
   already carries the names.
2. **Fix the templates first.** The Fractal and Fractal² tactic pages and the Sacred Divide grid account for most of
   the gaps. Fix the generator and every page follows.
3. **For the prose books:** credit at first use in each chapter ("perspecticide, Evan Stark's term"), plus a short
   "Terms and who coined them" list in each book's About or colophon section.
4. **Make the scan a deploy gate.** Run `scripts/credit-scan.py` before any book deploy, and refuse to deploy if a
   Tier A term is uncredited. That is the same rule the Decoder build already enforces.
5. **Add to the scan's list** whenever a new coined term enters a book.
